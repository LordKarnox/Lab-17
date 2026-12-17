"""
Program Name: java_repos_visual.py (submitted as Lab17_bdeevech-2.py)
Author: Deevech Boston
Purpose: Use the GitHub Search API to find the most-starred Java
         repositories, parse the JSON response, handle request and
         data errors, and plot the results as an interactive bar chart
         with plotly. The chart is saved as java_repos.html.
Starter Code: Based on python_repos_visual.py from "Python Crash Course,"
              3rd Edition, by Eric Matthes (No Starch Press).
              https://github.com/ehmatthes/pcc_3e
Date: 12/17/2026
"""

import requests
import plotly.express as px

LANGUAGE = "java"
OUTPUT_FILE = "java_repos.html"

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += f"?q=language:{LANGUAGE}+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}

try:
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Error: could not get data from the GitHub API.\n{e}")
    raise SystemExit(1)

try:
    response_dict = r.json()
    repo_dicts = response_dict["items"]
except (ValueError, KeyError) as e:
    print(f"Error: the API response was not in the expected format.\n{e}")
    raise SystemExit(1)

# Process repository information.
repo_links, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    # Turn repo names into active links.
    repo_name = repo_dict.get("name", "Unknown")
    repo_url = repo_dict.get("html_url", "")
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)

    stars.append(repo_dict.get("stargazers_count", 0))

    # Build hover texts. Some repos have no description, so use a default.
    owner = repo_dict.get("owner", {}).get("login", "Unknown owner")
    description = repo_dict.get("description") or "No description provided."
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

# Make visualization.
title = "Most-Starred Java Projects on GitHub"
labels = {"x": "Repository", "y": "Stars", "color": "Stars"}
fig = px.bar(
    x=repo_links,
    y=stars,
    title=title,
    labels=labels,
    hover_name=hover_texts,
    color=stars,
    color_continuous_scale="Viridis",
)

fig.update_layout(
    title_font_size=28,
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
)

fig.update_traces(marker_opacity=0.8)

fig.write_html(OUTPUT_FILE)
fig.show()
