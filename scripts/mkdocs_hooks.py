"""Include the Mermaid module from the scripts directory in the site."""

from pathlib import Path

from mkdocs.structure.files import File


def on_files(files, config):
    files.append(
        File(
            "mermaid.mjs",
            src_dir=str(Path(__file__).resolve().parent),
            dest_dir=config.site_dir,
            use_directory_urls=config.use_directory_urls,
        )
    )
    return files
