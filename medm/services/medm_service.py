import requests

class MEDMService:
    GRAPHQL_URL = "https://developer.api.autodesk.com/medm/v2/graphql"

    def __init__(self, token):
        self.token = token

    def get_headers(self):
        return {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json'
        }

    def execute_query(self, query, variables=None):
        payload = {"query": query}
        if variables:
            payload["variables"] = variables
        
        response = requests.post(
            self.GRAPHQL_URL,
            headers=self.get_headers(),
            json=payload
        )
        response.raise_for_status()
        return response.json()

    def get_collections(self, limit=10):
        query = """
        query GetCollections($input: CollectionsInput!) {
          collections(input: $input) {
            collections {
              id
              name
            }
            pagination {
              cursor
              pageSize
            }
          }
        }
        """
        variables = {"input": {"pagination": {"limit": limit}}}
        return self.execute_query(query, variables)

    def get_projects(self, collection_id):
        query = """
        query GetProjects($input: ProjectsByCollectionIdInput!) {
          projectsByCollectionId(input: $input) {
            projects {
              id
              name
              description
              state
              hasChildren
            }
          }
        }
        """
        variables = {"input": {"collectionId": collection_id}}
        return self.execute_query(query, variables)

    def get_assets(self, project_id):
        query = """
        query GetAssets($input: AssetsByProjectIdInput!) {
          assetsByProjectId(input: $input) {
            assets {
              id
              name
              description
              assetTypeIds
              components {
                name
              }
            }
          }
        }
        """
        variables = {
            "input": {
                "projectId": project_id,
                "sort": {"field": "created.date", "order": "DESC"}
            }
        }
        return self.execute_query(query, variables)
