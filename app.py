import gradio as gr

def calc(nums: str) -> dict:
    numbers = [int(x.strip()) for x in nums.split(",") if x.strip()]
    return {"code": "TDSH-6305A9", "count_even": sum(n % 2 == 0 for n in numbers)}

gr.Interface(fn=calc, inputs="text", outputs="json", api_name="calc").launch()
