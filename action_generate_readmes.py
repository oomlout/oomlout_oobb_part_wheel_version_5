"""Refresh the wheel catalogue and paired READMEs from already generated files."""
from working_navigation import main

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter",default="")
    main(**vars(parser.parse_args()))
    import working_showcase
    working_showcase.main()
