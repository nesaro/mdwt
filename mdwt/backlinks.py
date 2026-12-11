import glob
import cog
import subprocess
import os
from .tools import (
    get_file_base_name,
    find_links_in_file,
    get_wiki_path,
    get_file_base_name,
)


def print_backlinks(
    *,
    files_to_exclude_links_from=frozenset(),
    ignore_links=frozenset(),
    ignore_cog=True,
):
    current_file_base_name = get_file_base_name(cog.inFile)
    files_to_exclude_links_from = {cog.inFile} | files_to_exclude_links_from
    found_links = set()
    for file_to_include_links_from in files_to_exclude_links_from:
        links = find_links_in_file(file_to_include_links_from, ignore_cog=ignore_cog)
        found_links |= set(links)
    found_links |= ignore_links
    wiki_path = get_wiki_path(cog.inFile)
    wiki_files = glob.glob(os.path.join(wiki_path, "**/*.md"), recursive=True)
    wiki_files = [x for x in wiki_files if "/automated/" not in x]
    term_for_regex = rf"\[\[{current_file_base_name}\]\]"
    subprocess_call = ["grep", "-l", "-E", term_for_regex] + sorted(wiki_files)
    link_set = set()
    try:
        output_str = subprocess.run(
            args=subprocess_call, capture_output=True, check=True
        ).stdout.decode()
    except subprocess.CalledProcessError as e:
        if e.returncode != 1:
            cog.outl(str(e))
            cog.outl("\n".join(wiki_files))
    else:
        for full_path in sorted(output_str.split("\n")):
            if not full_path:
                continue
            base_name = get_file_base_name(full_path)
            if base_name in {current_file_base_name, "index", "archive"}:
                continue
            if f"[[{base_name}]]" in found_links:
                continue
            link_set.add(f"[[{base_name}]]")
            cog.outl(f"* [[{base_name}]]")
    return link_set
