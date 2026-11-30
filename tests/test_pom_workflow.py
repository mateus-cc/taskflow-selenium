from pages.task_page import TaskPage


def test_fluxo_completo_cadastro_conclusao_e_exclusao(driver, base_url):
    page = TaskPage(driver, base_url)
    page.open()

    page.add_task("Implementar Page Object Model", priority="alta")
    assert page.wait_for_toast() == "Tarefa adicionada com sucesso!"
    assert page.get_task_titles() == ["Implementar Page Object Model"]

    page.complete_task_by_index(0)
    assert page.get_counter_text() == "0 pendente(s) | 1 concluída(s)"

    page.delete_task_by_index(0)
    assert page.get_task_titles() == []
    assert page.get_counter_text() == "0 pendente(s) | 0 concluída(s)"


def test_contador_atualiza_corretamente_com_multiplas_tarefas(driver, base_url):
    page = TaskPage(driver, base_url)
    page.open()

    page.add_task("Modelar cenários", priority="alta")
    page.add_task("Escrever seletores", priority="media")
    page.add_task("Publicar no GitHub", priority="baixa")

    page.complete_task_by_index(1)

    assert page.get_counter_text() == "2 pendente(s) | 1 concluída(s)"

    page.filter_by("done")
    assert page.get_task_titles() == ["Escrever seletores"]

    page.filter_by("pending")
    assert page.get_task_titles() == ["Modelar cenários", "Publicar no GitHub"]