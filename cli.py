import argparse

def build_parser(): 
    parser = argparse.ArgumentParser(
            prog="v16",
            allow_abbrev=False,
        )
    subparsers = parser.add_subparsers(dest="command")

    sr = subparsers.add_parser(
        "sr"
    )
    sr.add_argument("--value")
    sr.add_argument("--size", type=int)
    sr.add_argument("--steps")
    
    return parser
