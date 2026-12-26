"""Publish only after the native CAD stage has completed successfully."""


def main(**kwargs):
    import working_action
    import working_svg
    import working_3mf
    import working_presentation
    import working_hero
    import working_navigation
    import working_validate
    import working_pieces
    import working_assembly

    working_action.main(**kwargs)
    working_svg.main(**kwargs)
    working_pieces.main(**kwargs)
    working_3mf.main(**kwargs)
    working_presentation.main(**kwargs)
    if not kwargs.get("filter"):
        working_hero.main(**kwargs)
    working_assembly.main(**kwargs)
    working_navigation.main(**kwargs)
    working_validate.main(**kwargs)


if __name__ == "__main__":
    main()
