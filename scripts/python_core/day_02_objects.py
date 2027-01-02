from copy import deepcopy


def create_chat(user_id: int, messages:list[dict[str, str]] | None = None) -> dict:
    if messages is None:
        messages_copy = []

    else:
        messages_copy = deepcopy(messages)
    return {
        "user_id": user_id,
        "messages": messages_copy,
        "settings": {
            "temperature": 0.7,
            "tags": []
        }
    }


def add_message(chat:dict, role:str, content:str) -> None:
    chat["messages"].append({
        "role": role,
        "content": content
    })


def duplicate_chat(chat:dict) -> dict:
    copy_chat = deepcopy(chat)
    return copy_chat


def clear_chat(chat: dict) -> None:
    chat["messages"].clear()



if __name__ == "__main__":
    chat1 = create_chat(1)
    chat2 = create_chat(2)

    add_message(chat1, "user", "Привет")

    assert len(chat1["messages"]) == 1
    assert len(chat2["messages"]) == 0

    chat3 = duplicate_chat(chat1)

    add_message(chat3, "assistant", "Здравствуйте")

    assert len(chat1["messages"]) == 1
    assert len(chat3["messages"]) == 2

    chat3["settings"]["tags"].append("Python")
    chat3["settings"]["temperature"] = 0.2

    assert chat1["settings"]["tags"] == []
    assert chat1["settings"]["temperature"] == 0.7

    assert chat1["messages"] is not chat3["messages"]

    id_chat1 = id(chat1)

    clear_chat(chat1)

    assert chat1["messages"] == []
    assert chat1["user_id"] == 1
    assert id_chat1 == id(chat1)

    original_messages = [
        {
            "role": "user",
            "content": "Привет"
        }
    ]

    chat4 = create_chat(4, original_messages)
    chat5 = create_chat(5, original_messages)

    chat4["messages"][0]["content"] = "Изменено"

    assert chat5["messages"][0]["content"] == "Привет"

    assert original_messages[0]["content"] == "Привет"