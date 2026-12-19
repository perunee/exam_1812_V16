import argparse

def build_parser(): 
    parser = argparse.ArgumentParser(
            prog="v16",
            allow_abbrev=False,
        )
    subparsers = parser.add_subparsers(dest="command")


    parser.add_argument("--values",nargs="+",type=int)
    parser.add_argument("--size", type=int)
    parser.add_argument("--step", type=int, required=False)
    
    return parser
