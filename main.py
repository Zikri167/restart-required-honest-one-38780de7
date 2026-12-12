import os

LINE = (
    "Restart required to install updates. I waited for your screen-share "
    "with your boss, then reopened 'how to quit without notice' and "
    "'Salary_Negotiation_FINAL_v9'. He read aloud: 'Without notice?'"
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
