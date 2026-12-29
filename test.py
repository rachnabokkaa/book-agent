import asyncio
from dataclasses import replace
from claude_agent_sdk import query, ResultMessage
from agent import options

FIX = """
One disliked trait is not a dealbreaker. Weigh it against
what the reader loved before deciding."""
new_options = replace(options, system_prompt=options.system_prompt + FIX)

async def run(taste, book, opts, label, out):
    prompt = f"My taste: {taste}\nShould I read {book}?"
    print("Testing:", label, book)
    try:
        async for message in query(prompt=prompt, options=opts):
            if isinstance(message, ResultMessage):
                out.write(f"=== {label}: {book} ===\n{message.result}\n\n")
    except Exception as error:
        out.write(f"=== {label}: {book} ===\nERROR: {error}\n\n")
    out.flush()

async def main():
    with open("taste.txt") as f:
        taste = f.read()
    with open("books.txt") as f:
        books = [line.strip() for line in f if line.strip()]
    with open("results.txt", "w") as out:
        for line in books:
            book = line.removeprefix("new:").strip()
            if line.startswith("new:"):
                await run(taste, book, options, "OLD", out)
            await run(taste, book, new_options, "NEW", out)

asyncio.run(main())