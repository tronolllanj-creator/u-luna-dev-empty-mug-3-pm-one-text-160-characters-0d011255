import os

TEXT = "Sticky note says deadlines, it is 3 PM, refill me or watch me unionize with the stapler for better hours."


def main():
    # Get output dir from env or default
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    
    # Validate content length and strip
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content validation")
    
    # Create main output directory
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    # Write content to main path
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(out_path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
