import os

def main():
    text = 'The standup froze when his screen share revealed forty-seven tabs, three pinned to job boards. "Can everyone see my—"\n'
    
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()