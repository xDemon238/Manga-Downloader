import re
from urllib.parse import urlparse, parse_qs


def get_api(url: str) -> dict:
    slug_match = re.search(r"/ru/(?P<slug>[^/]+)", url)

    if not slug_match:
        return {"error": "Не удалось найти мангу."}
    slug = slug_match.group("slug")
    api_url_base = f"https://api.cdnlibs.org/api/manga/{slug}/chapter"

    param_names = []

    parsed_url = urlparse(url)
    query_params = parse_qs(parsed_url.query)
    if 'bid' in query_params and query_params['bid'][0].isdigit():
        param_names.append({"branch_id": int(query_params['bid'][0])})

    if re.search(r"/c\d+", url):
        param_names.append("number")

    if re.search(r"/v\d+", url):
        param_names.append("volume")

    return {
        "API_URL": api_url_base,
        "params": param_names,
        "manga_name": slug
    }
