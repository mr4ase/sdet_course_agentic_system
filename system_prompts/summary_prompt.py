# system_prompts/summary_prompt.py

from langchain_core.prompts import ChatPromptTemplate

SUMMARY_RULES = (
    "Пиши резюме на русском языке. "
    "Сохрани: какое задание выполняет студент, какие решения он присылал и чем закончились прогоны, "
    "что ему уже объясняли, где он затрудняется, о чём просил. "
    "Не приводи готовых решений заданий. Пиши кратко, без вступлений."
)

initial_summary_prompt = ChatPromptTemplate.from_messages([
    ("placeholder", "{messages}"),
    ("user", "Составь резюме переписки выше. " + SUMMARY_RULES),
])

existing_summary_prompt = ChatPromptTemplate.from_messages([
    ("placeholder", "{messages}"),
    ("user",
     "Резюме переписки до этого момента: {existing_summary}\n\n"
     "Дополни это резюме с учётом новых сообщений выше. " + SUMMARY_RULES),
])