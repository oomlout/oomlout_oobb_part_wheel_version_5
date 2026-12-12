import copy

def main(**kwargs):
    import action_make_all
    action_make_all.main(**kwargs)


def run(**kwargs):

    import working_cad
    selected_solidcraft = working_cad.solidcraft_mode(kwargs.get("run_solidcraft", False))
    native_context = dict(kwargs.pop("solidcraft_context", None) or {})
    if kwargs.get("filter"):
        native_context["part_filter"] = kwargs["filter"]
    if selected_solidcraft == "working_scad":
        native_context["recipe_source"] = "working_scad"
    native_context["export_extras"] = kwargs.pop("export_extras", native_context.get("export_extras", False))
    native_context["export_stl"] = kwargs.pop("export_stl", native_context.get("export_stl", False))
    native_context["verify_solidcraft"] = kwargs.pop("verify_solidcraft", native_context.get("verify_solidcraft", False))


    kwargs_2 = copy.deepcopy(kwargs)
    #pop run and generate variables from kwargs
    pop_values = ["run_oomp_populate", "run_oomp", "run_scad", "run_action", "generate_stl", "run_svg", "run_solidcraft", "solidcraft_context"]
    for key in pop_values:
        kwargs_2.pop(key, None)


    if kwargs.get("run_oomp_populate", False):
        import working_oomp_populate
        working_oomp_populate.main(**kwargs_2)

    if kwargs.get("run_oomp", False):
        import working_oomp
        oomp_kwargs = copy.deepcopy(kwargs_2)
        if kwargs.get("run_solidcraft", False):
            oomp_kwargs["wait_for_completion"] = True
        working_oomp.main(**oomp_kwargs)

    if kwargs.get("run_scad", False):
        kwargs2 = copy.deepcopy(kwargs_2)
        if kwargs.get("generate_stl", False):
            kwargs2["typ"] = "all"
        import working_scad
        working_scad.main(**kwargs2)

    if kwargs.get("run_svg", False):
        import working_svg
        working_svg.main(**kwargs_2)


    if kwargs.get("run_action", False):
        import working_action
        working_action.main(**kwargs)

    # Finish native exports before making any printer files or README pages.
    if kwargs.get("run_solidcraft", False):
        import working_solidcraft
        working_solidcraft.main(solidcraft_context=native_context)

    if kwargs.get("publish", False) and selected_solidcraft and native_context["export_stl"]:
        import working_publish
        working_publish.main(**kwargs_2)




if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
