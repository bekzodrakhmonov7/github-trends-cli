import argparse
import requests
from datetime import datetime, timedelta
import json

parser = argparse.ArgumentParser(prog="Github-Trends-CLI", description="CLI application to fetch most starred github repositories")
parser.add_argument("-d", "--duration", type=str, nargs='?', default="week", choices=["day", "week", "month", "year"], help="Filter repositories by time (Default='week')")
limit = parser.add_argument("-l", "--limit", type=int, nargs='?', default=10, help="Limit the number of repositories (Default=10)")

args = parser.parse_args()

if args.duration == "day":
    range = timedelta(days=1)
elif args.duration == "month":
    range = timedelta(days=30)
elif args.duration == "year":
    range = timedelta(days=365)
else:
    range = timedelta(weeks=1)

target_date = (datetime.now() - range).strftime("%Y-%m-%d")

url = "https://api.github.com/search/repositories"
filters = {"q": f"is:public created:>{target_date}", "sort": "stars", "order": "desc", "per_page": args.limit, "page": 1}

response = requests.get(url=url, params=filters)
response = json.loads(response.content.decode('utf-8'))

final_response = {}
for item in response["items"]:
    final_response.update({f"{item["full_name"]}": {"owner": item["owner"]["login"], "description": item["description"], "stars": item["stargazers_count"], "language": item["language"]}})

print(json.dumps(final_response, indent=2))