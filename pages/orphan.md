`cog
from collections import defaultdict
import glob
import os
from mdwt.mdwt import WIKI_PATH, extract_name_from_markdown_path
from mdwt.markdown import find_links_in_markdown_text_recursive
def get_links_from_filename(filename):
    import marko
    md_parser = marko.Markdown()
    with open(filename) as f:
        parsed = md_parser.parse(f.read())
    return set((x[0] for x in find_links_in_markdown_text_recursive(parsed)))

def basename_from_filename(filename):
    return extract_name_from_markdown_path(filename).split("/")[-1]

file_paths = glob.glob(os.path.join(WIKI_PATH, '**/*.md'), recursive=True)
all_files = {basename_from_filename(x):x for x in file_paths}
all_basenames = set(all_files.keys())
to_see_nodes = {"index"}
visited_nodes = {"orphan"}
broken_links = defaultdict(set)
while to_see_nodes:
    element = to_see_nodes.pop()
    if element in visited_nodes:
       continue
    if element not in all_files:
       continue
    file_name = all_files[element]
    links = get_links_from_filename(file_name)
    #if element == "blog":
    #    cog.outl(f"{element} {file_name} : {links}")
    new_links = links - visited_nodes
    #cog.outl(f"{new_links}{to_see_nodes}")
    to_see_nodes |= new_links
    broken_new_links = new_links - all_basenames
    if broken_new_links:
        broken_links[element] |= broken_new_links
    visited_nodes.add(element)

orphan_nodes = set(all_files.keys()) - visited_nodes
for orphan_node in sorted(orphan_nodes):
    cog.outl(f"* [[{orphan_node}]]")
cog.outl("## broken")
for broken_source, broken_links in sorted(broken_links.items()):
    cog.outl(f"* [[{broken_source}]] {sorted(broken_links)}")
cog`
`end`
