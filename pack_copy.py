"""Create a verified, independent pack for engines without a run-time draft list option."""
import os
from pathlib import Path
import shutil
import tempfile

from model_file import ModelFile, ModelWriter, SECTION_ALIGN


def write_copy(model, output: Path, data: bytes):
    if output.suffix != ".basalt":
        raise ValueError("use a new .basalt filename for --pack-copy")
    if output.exists():
        raise FileExistsError(output)
    if len(model.parts) != 1:
        raise ValueError("pack copy requires a single-file pack")
    name = "mtp/draft_vocab"
    if name not in model.names() or not model.verify(name):
        raise ValueError("missing or corrupt draft vocabulary")
    if shutil.disk_usage(output.parent).free < model.total_bytes + SECTION_ALIGN:
        raise ValueError("insufficient free disk space for a full copy")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        path = str(Path(tmp) / "candidate.basalt")
        writer = ModelWriter(path, exclusive=True)
        try:
            for key in model.names():
                if key == name:
                    writer.add_bytes(key, data)
                else:
                    writer.add_file(key, *model.at(key))
            writer.close()
        finally:
            writer.f.close()
        with open(path, "r+b") as f:
            os.fsync(f.fileno())
        check = ModelFile(path)
        if check.names() != model.names() or check.read(name) != data:
            raise ValueError("section table or draft payload mismatch")
        for key in model.names():
            if key != name and check.sections[key] != model.sections[key]:
                raise ValueError(f"{key}: changed content or layout")
            if not check.verify(key):
                raise ValueError(f"{key}: verification failed")
        # Same filesystem, atomic no-clobber publication after verification.
        os.link(path, output)
