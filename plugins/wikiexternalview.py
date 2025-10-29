from airflow.plugins_manager import AirflowPlugin

class WikiExternalViewPlugin(AirflowPlugin):
    name = "wiki_external_view"
    
    external_views = [
        {
            "name": "Wikipedia Search",
            "href": "https://en.wikipedia.org/wiki/Main_Page",
            "destination": "dag",
            "url_route": "wikipedia_search"
        }
    ]
    
    