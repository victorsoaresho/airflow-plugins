from airflow.plugins_manager import AirflowPlugin

class DocsEtlViewPlugin(AirflowPlugin):
    name = "docs_etl_view"
    
    external_views = [
        {
            "name": "ETL Documentation",
            "href": "https://docs.google.com/document/d/1-qBaNHYLZgz2mAKR2dNVd64-omaMDrnsCbYUYLze9lo/edit?tab=t.0#heading=h.smcap6tnqbe9",
            "destination": "dag",
            "url_route": "etl_documentation"
        }
    ]