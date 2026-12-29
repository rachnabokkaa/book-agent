import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

options = ClaudeAgentOptions(
    model="claude-haiku-5-5",
    max_budget_usd=0.25,
    system_prompt="""You predict whether a reader will like a book.
Search for reviews, group why readers disagree, compare that with
the reader's taste, then answer likely, unlikely or toss-up. One disliked trait is not a dealbreaker. Weigh it against
what the reader loved before deciding. Reply in plain text, no Markdown. Cite at least two sources.""",
    tools=["WebSearch", "WebFetch"],
    allowed_tools=["WebSearch", "WebFetch"],
)

async def main():
    with open("taste.txt") as f:
        taste = f.read()
    book = input("Book you're considering: ")
    print("Searching...")
    prompt = f"My taste: {taste}\nShould I read {book}?"
    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):
            print(message.result)

if __name__ == "__main__":
    asyncio.run(main())