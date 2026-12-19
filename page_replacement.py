def simulate_fifo(pages: list[int], frames: int):
    memory = []
    faults = 0
    history = []

    for p in pages:
        if p in memory:
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(memory) >= frames:
                memory.pop(0)
            memory.append(p)
        history.append((p, list(memory), status))
    return faults, history


def simulate_lru(pages: list[int], frames: int):
    memory = []
    faults = 0
    history = []

    for p in pages:
        if p in memory:
            memory.remove(p)
            memory.append(p)
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(memory) >= frames:
                memory.pop(0)
            memory.append(p)
        history.append((p, list(memory), status))
    return faults, history


def run_report(name: str, faults: int, history, total: int):
    hits = total - faults
    hit_rate = (hits / total) * 100
    print(f"\n=== {name} ===")
    for p, mem, status in history:
        print(f"Sayfa {p:>2} -> Cerceveler: {str(mem):<14} [{status}]")
    print(f"Toplam Page Fault: {faults} | Hit Orani: %{hit_rate:.1f}")


if __name__ == "__main__":
    ref_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    frame_count = 3

    f_fifo, h_fifo = simulate_fifo(ref_string, frame_count)
    run_report("FIFO", f_fifo, h_fifo, len(ref_string))

    f_lru, h_lru = simulate_lru(ref_string, frame_count)
    run_report("LRU", f_lru, h_lru, len(ref_string))
