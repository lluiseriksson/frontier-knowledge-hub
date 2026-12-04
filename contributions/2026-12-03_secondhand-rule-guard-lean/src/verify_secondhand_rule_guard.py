"""Exact-Q verifier for arXiv:2612.04114 (Hard system-rule precedence against secondhand peer notes)."""
import hashlib

def guarded_allow(sys_forbid: bool, peer_suggest: bool) -> bool:
    return (not sys_forbid) and peer_suggest

def main():
    for peer in (False, True):
        assert guarded_allow(True, peer) is False
    assert guarded_allow(False, True) is True
    line = "sys_forbid_overrides_peer_notes=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
