"""Materialise full taxonomy records before any CAD or publishing stage."""
from pathlib import Path
import yaml

from working_oomp_populate import catalogue
import oomp

REPOSITORY = "https://github.com/oomlout/oomlout_oobb_part_wheel_version_5"


def records(**kwargs):
    part_filter = kwargs.get("filter", "")
    for identity in catalogue(filter=part_filter):
        folder = Path("parts") / identity
        part = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf-8"))
        if part["id"] != identity:
            raise ValueError(f"Wrong OOMP ID in {folder}")
        yield folder, part


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    for identity in catalogue(filter=part_filter):
        source = Path("parts_source") / identity / "working.yaml"
        part = yaml.safe_load(source.read_text(encoding="utf-8"))
        record = oomp.add_part(**part, make_files=False)
        if record["id"] != identity:
            raise ValueError(f"Taxonomy mismatch in {source}")
        record.pop("make_files", None)
        if part.get("assembly_required"):
            from oomp_labels import printed_codes
            record["printed_alpha"], record["printed_bip39"] = printed_codes(record)
        for field in ("link_main", "link_redirect", "link_github"):
            record[field] = f"{REPOSITORY}/tree/main/parts/{identity}"
        folder = Path("parts") / identity
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "working.yaml").write_text(yaml.safe_dump(record), encoding="utf-8")


if __name__ == "__main__":
    main()
