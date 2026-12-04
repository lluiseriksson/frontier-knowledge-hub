"""Exact-Q verifier for arXiv:2612.02664 (Chunked diffusion policy runtime failure-alarm step savings)."""
import hashlib

def main():
    total_chunks, yield_chunk, chunk_len = 20, 7, 16
    assert yield_chunk <= total_chunks
    saved_steps = (total_chunks - yield_chunk) * chunk_len
    assert total_chunks * chunk_len - yield_chunk * chunk_len == saved_steps == 208
    line = f"total_steps={total_chunks*chunk_len} yield_at={yield_chunk*chunk_len} saved={saved_steps}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
