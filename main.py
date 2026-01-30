import sys
from medm.services.medm_service import MEDMService
from medm.cli.formatter import CLIFormatter
from config import AUTH_TOKEN

def get_input_ids(args, index):
    """Get IDs from arguments or stdin."""
    if len(args) > index:
        return [args[index]]
    
    if not sys.stdin.isatty():
        return [line.strip() for line in sys.stdin.read().split() if line.strip()]
    
    return []

def main():
    if len(sys.argv) < 2:
        CLIFormatter.print_help()
        return

    raw_mode = "-raw" in sys.argv
    args = [arg for arg in sys.argv if arg != "-raw"]
    command = args[1].lower()

    service = MEDMService(AUTH_TOKEN)
    formatter = CLIFormatter()

    try:
        if command in ["getcollections", "getcollection"]:
            if not raw_mode:
                formatter.print_info("Fetching collections...")
            result = service.get_collections()
            formatter.display_collections(result, raw=raw_mode)

        elif command in ["getprojects", "getproject"]:
            collection_ids = get_input_ids(args, 2)
            if not collection_ids:
                formatter.print_error("Missing collection_id")
                formatter.print_help()
                return
            
            for cid in collection_ids:
                if not raw_mode:
                    formatter.print_info(f"Fetching projects for collection {cid}...")
                result = service.get_projects(cid)
                formatter.display_projects(result, raw=raw_mode)

        elif command in ["getassets", "getasset"]:
            project_ids = get_input_ids(args, 2)
            if not project_ids:
                formatter.print_error("Missing project_id")
                formatter.print_help()
                return
            
            for pid in project_ids:
                if not raw_mode:
                    formatter.print_info(f"Fetching assets for project {pid}...")
                result = service.get_assets(pid)
                formatter.display_assets(result, raw=raw_mode)

        else:
            formatter.print_error(f"Unknown command: {command}")
            formatter.print_help()

    except Exception as e:
        formatter.print_error(str(e))

if __name__ == "__main__":
    main()
