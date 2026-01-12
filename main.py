import feedparser
url_to_parse = input("Enter the url to parse: ")

data = feedparser.parse(url_to_parse)

def get_location(rss_feed):
    """This function returns the location of the rss feed."""
    arr = data['feed']['title'].split(' ')
    return f"{arr[-2]} {arr[-1]}"

def get_entries(rss_feed):
    """This function returns the entries of the rss feed."""
    info = []
    for entry in rss_feed.entries:
        day = entry['title'].split(' ')[0]
        link = entry['link']
        description = entry['description']
        info.append([day,link,description])
    return info

location = data['feed']['title']
entries=get_entries(data)

print(f"The weather for {location}")

for item in entries:
    print(f"""
    ===========
    The weather for {item[0]}\n
    The information can be gathered from {item[1]}\n
    {(item[2])}
    """)

print("That's all folks!!")