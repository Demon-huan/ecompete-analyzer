import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="eCompete - 多Agent电商竞品分析")
    parser.add_argument("--demo",action="store_true",default=True)
    parser.add_argument("--categories",nargs="+",default=None)
    args = parser.parse_args()
    path = Orchestrator().run(categories=args.categories)
    print(f"\n? 完成！报告: {path}")

if __name__ == "__main__": main()
