"""Zero-dependency Prefect Serverless environment check."""
import os, platform, shutil, time
from pathlib import Path

def environment() -> dict:
    disk = shutil.disk_usage("/tmp")
    fonts = []
    for root in (Path("/usr/share/fonts"), Path("/usr/local/share/fonts")):
        if root.exists():
            fonts.extend(str(p) for p in list(root.rglob("*.ttf"))[:20])
    mem = {}
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith(("MemTotal:", "MemAvailable:")):
                k, v = line.split(":", 1); mem[k] = v.strip()
    except OSError:
        pass
    return {
        "unix": time.time(), "python": platform.python_version(),
        "platform": platform.platform(), "machine": platform.machine(),
        "uid": os.getuid() if hasattr(os, "getuid") else None,
        "cpu_count": os.cpu_count(), "memory": mem,
        "tmp_total_bytes": disk.total, "tmp_free_bytes": disk.free,
        "ffmpeg": shutil.which("ffmpeg"), "ffprobe": shutil.which("ffprobe"),
        "fonts_sample": fonts[:20],
    }
