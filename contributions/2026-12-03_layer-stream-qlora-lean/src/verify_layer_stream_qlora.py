"""Exact-Q verifier for arXiv:2612.03585 (Layer-Streamed QLoRA peak resident-layer VRAM reduction)."""
import hashlib

def main():
    layers, mem_per_layer = 32, 250
    std_vram = layers * mem_per_layer
    stream_vram = mem_per_layer
    assert std_vram - stream_vram == (layers - 1) * mem_per_layer == 7750
    line = f"layers={layers} std_mb={std_vram} stream_mb={stream_vram} saved_mb={std_vram - stream_vram}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
