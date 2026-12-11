import datetime
import glob
import cog
from .mdwt import WIKI_PATH
from .tools import find_links_in_file
from .backlinks import print_backlinks


def print_links_to_day_file(day_string, prefix="", ignore_links=frozenset()):
    import os.path

    day_without_hyphens = day_string.replace("-", "")
    list_of_paths = glob.glob(
        f"**/{day_without_hyphens}*.md", root_dir=WIKI_PATH, recursive=True
    )
    list_of_files = [os.path.basename(x) for x in list_of_paths]
    list_of_files_no_extension = sorted([os.path.splitext(x)[0] for x in list_of_files])
    for doc in list_of_files_no_extension:
        if f"[[{doc}]]" in ignore_links:
            continue
        cog.outl(f"{prefix}* [[{doc}]]")


def print_daily_summary(daily_string: str | None = None):
    if daily_string is None:
        daily_string = get_file_base_name(cog.inFile)
    existing_links = find_links_in_file(cog.inFile)
    backlinks = print_backlinks(ignore_links=existing_links)
    existing_links |= backlinks
    print_links_to_day_file(daily_string, ignore_links=existing_links)
