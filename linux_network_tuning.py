import anthropic


def generate_linux_network_tuning():
    client = anthropic.Anthropic()

    print("Generating Linux network tuning code...\n")

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=4096,
        thinking={"type": "adaptive"},
        messages=[
            {
                "role": "user",
                "content": "리눅스 네트워크 튜닝 코드 만들어줘",
            }
        ],
    ) as stream:
        for event in stream:
            if event.type == "content_block_start":
                if event.content_block.type == "thinking":
                    print("[Thinking...]")
                elif event.content_block.type == "text":
                    print("[Response:]")
            elif event.type == "content_block_delta":
                if event.delta.type == "thinking_delta":
                    print(event.delta.thinking, end="", flush=True)
                elif event.delta.type == "text_delta":
                    print(event.delta.text, end="", flush=True)

        final_message = stream.get_final_message()
        print(f"\n\nInput tokens: {final_message.usage.input_tokens}")
        print(f"Output tokens: {final_message.usage.output_tokens}")


if __name__ == "__main__":
    generate_linux_network_tuning()
