import os
import time
import psutil
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("pc-doctor")


@mcp.tool()
def get_cpu_memory() -> dict:
    """Return current CPU and memory usage of the computer."""
    mem = psutil.virtual_memory()
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "cpu_cores": psutil.cpu_count(),
        "memory_percent": mem.percent,
        "memory_used_gb": round(mem.used / 1024**3, 2),
        "memory_total_gb": round(mem.total / 1024**3, 2),
    }

@mcp.tool()
def list_top_processes(sort_by: str = "cpu", limit: int = 10) -> list:
    """List the processes using the most resources.

    sort_by: "cpu" to sort by CPU usage, or "memory" to sort by memory usage.
    limit: how many processes to return.
    """
    # First call primes the CPU counters; a short pause gives real values
    procs = list(psutil.process_iter(["pid", "name"]))
    for p in procs:
        try:
            p.cpu_percent(None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    time.sleep(1)
    results = []
    cores = psutil.cpu_count() or 1
    own_pid = os.getpid()
    for p in procs:
        try:
            if p.pid in (0, own_pid):
                continue  # skip System Idle Process and this server itself
            results.append({
                "pid": p.pid,
                "name": p.info["name"],
                "cpu_percent": round(p.cpu_percent(None) / cores, 1),
                "memory_mb": round(p.memory_info().rss / 1024**2, 1),
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    key = "memory_mb" if sort_by == "memory" else "cpu_percent"
    results.sort(key=lambda r: r[key], reverse=True)
    return results[:limit]


@mcp.tool()
def get_disk_usage() -> list:
    """Return used and free space for each disk drive on the computer."""
    disks = []
    for part in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(part.mountpoint)
        except (PermissionError, OSError):
            continue
        disks.append({
            "drive": part.mountpoint,
            "total_gb": round(usage.total / 1024**3, 1),
            "used_gb": round(usage.used / 1024**3, 1),
            "free_gb": round(usage.free / 1024**3, 1),
            "percent_used": usage.percent,
        })
    return disks



if __name__ == "__main__":
    mcp.run()