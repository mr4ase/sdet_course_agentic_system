# main.py

from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig

from graph.graph import graph
from src.graph_helpers import resolve_pending
from loguru_config import logger

# test_msg_for_tutor = HumanMessage(content="Привет")

# test_msg_for_tutor = HumanMessage(
#     content="а, понял! вот так?\n```python\ndef test_addition():\n    assert 2 + 2 == 4\n```"
# )

# test_msg_for_tutor = HumanMessage(
#     content="А так?\n```python\ndef test_addition():\n    assert 2 + 2 == 6\n```"
# )

# test_msg_for_tutor = HumanMessage(
#     content="а если вот так?\n```python\nimport pytest\n\n\n@pytest.fixture\ndef sample_data():\n    return {'x': 10}\n\n\ndef test_sample_data(sample_data):\n    assert sample_data['x'] == 10\n```"
# )

# test_msg_for_tutor = HumanMessage(
#     content="а если вот так?\n```python\ndef add(a, b):\n    return a + b\n```"
# )

# test_msg_for_tutor = HumanMessage(
#     content="Я не понял тему. Объясни еще раз, пожалуйста"
# )

test_msg_for_tutor = HumanMessage(content="В каком файле писать решение?")

# test_msg_for_tutor = HumanMessage(
#     content="ну так получше да, не понимаю что такое ассерт и что оно делает"
# )


config: RunnableConfig = {"configurable": {"thread_id": "1"}}

# state = graph.get_state(config).values
# progress = state["progress"]
# progress["current_position"] = {
#     "module_id": "002",
#     "lesson_id": "000003",
#     "task_id": "task-000003",
# }
# for lessons in progress["modules"].values():
#     for tasks in lessons.values():
#         for task in tasks.values():
#             task["task_given"] = True
#             task["passed"] = True
# graph.update_state(config, {"progress": progress})


resolve_pending(graph=graph, config=config)
graph.invoke({"messages": [test_msg_for_tutor]}, config=config)  # type: ignore[arg-type]
resolve_pending(graph=graph, config=config)

state = graph.get_state(config).values
messages = state["messages"]
for m in messages:
    m.pretty_print()

# TODO (ступень 15): заменить строковое сравнение ответа на кнопки в интерфейсе "да"/"нет"
# Сейчас оставляем текстовое "да"/"нет"; свободные формулировки не понимаются.

# print(graph.get_graph().draw_ascii())
# logger.info(f"SUMMARY: {state.get('summary')}")
