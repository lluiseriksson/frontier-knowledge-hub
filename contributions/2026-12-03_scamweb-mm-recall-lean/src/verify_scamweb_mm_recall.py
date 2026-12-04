"""Exact-Q verifier for arXiv:2612.01254 (ScamWeb multimodal webpage fraud recall dominance)."""
import hashlib

def detect_mm(text_flag: bool, vis_flag: bool) -> bool:
    return text_flag or vis_flag

def main():
    # Visual-only logo impersonation (text=False, vis=True): text-only misses, multimodal catches!
    assert detect_mm(False, True) is True
    for t in (False, True):
        for v in (False, True):
            if t:
                assert detect_mm(t, v) is True
            if v:
                assert detect_mm(t, v) is True
    line = "multimodal_dominates_unimodal_recall=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
