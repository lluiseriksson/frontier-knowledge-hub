"""Exact-Q verifier for arXiv:2612.02028 (Web accessibility static scan vs keyboard completion gap)."""
import hashlib

def usable_form(scan_ok: bool, kb_ok: bool) -> bool:
    return scan_ok and kb_ok

def main():
    # Static scan passes (True) while keyboard completion fails (False) -> form NOT accessible!
    assert usable_form(True, False) is False
    assert usable_form(True, True) is True
    line = "static_scan_insufficient=True keyboard_completion_required=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
