import os
import re


def get_file_base_name(full_path):
    current_file_name = os.path.basename(full_path)
    current_file_base_name, *_ = os.path.splitext(current_file_name)
    return current_file_base_name


def get_wiki_path(full_path: str):
    dir_path = os.path.dirname(full_path)
    while dir_path and not dir_path.endswith("wiki"):
        dir_path = os.path.split(dir_path)[0]
    if not dir_path:
        raise Exception
    return dir_path


def find_links_in_file(file_name, ignore_cog=True):
    found_links = set()
    with open(file_name) as f:
        content = f.read()
    cog_section = False
    for line in content.split("\n"):
        if ignore_cog:
            if line.startswith("`cog"):
                cog_section = True
            if cog_section and not "`end`" in line:
                continue
            cog_section = False
        links = re.findall(r"\[\[.*?\]\]", line)
        found_links |= set(links)
    return found_links
