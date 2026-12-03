def search_sentinel2(bbox, start_date, end_date, max_cloud=30, limit=20,
                     url="https://catalogue.dataspace.copernicus.eu/stac"):
    """Search STAC metadata only; this function does not download imagery."""
    try:
        from pystac_client import Client
    except ImportError as exc:
        raise RuntimeError("Install optional dependencies with: pip install -e '.[eo]'") from exc
    if len(bbox) != 4 or bbox[0] >= bbox[2] or bbox[1] >= bbox[3]:
        raise ValueError("bbox must be [min_lon,min_lat,max_lon,max_lat]")
    catalog = Client.open(url)
    search = catalog.search(collections=["sentinel-2-l2a"], bbox=bbox,
        datetime=f"{start_date}/{end_date}",
        query={"eo:cloud_cover": {"lt": max_cloud}}, max_items=limit)
    return [{"id": item.id, "datetime": str(item.datetime),
             "cloud_cover": item.properties.get("eo:cloud_cover"),
             "assets": list(item.assets.keys()), "collection": item.collection_id}
            for item in search.items()]
