from agent.react import react

if __name__ == "__main__":
    question = "北京今天天气怎么样？"
    answer = react(question)
    print(f"\n最终答案: {answer}")