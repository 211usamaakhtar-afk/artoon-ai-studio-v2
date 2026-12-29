import gradio as gr
import os

STYLE = """
Cute, premium quality 3D cartoon animation,
large expressive eyes, soft rounded characters,
colourful cinematic environment, detailed props,
smooth natural animation, beautiful lighting.
"""

def generate_prompt(story, mood, duration, camera):
    if not story.strip():
        return "Please enter your story first."

    return f"""
Create a {duration}-second 3D animated cartoon video.

STORY:
{story}

VISUAL STYLE:
{STYLE}

MOOD:
{mood}

CAMERA:
{camera}

FORMAT:
Vertical 9:16, 4K quality.

Keep character faces, clothes and colours
consistent throughout the video.

Use expressive emotions, smooth movement
and cinematic storytelling.

No watermark, logo or unwanted text.
"""

with gr.Blocks(title="Cartoon AI Studio") as app:

    gr.Markdown("# 🎬 Cartoon AI Studio")
    gr.Markdown("Create beautiful 3D cartoon video prompts!")

    story = gr.Textbox(
        label="Enter Your Story",
        placeholder="Write your cartoon story here...",
        lines=5
    )

    mood = gr.Dropdown(
        ["Emotional", "Funny", "Adventure",
         "Inspirational", "Suspense"],
        value="Emotional",
        label="Choose Mood"
    )

    duration = gr.Radio(
        ["5", "8", "10"],
        value="10",
        label="Video Duration"
    )

    camera = gr.Dropdown(
        ["Cinematic Camera",
         "Close-up Shots",
         "Smooth Camera Movement",
         "Dynamic Camera"],
        value="Cinematic Camera",
        label="Camera Style"
    )

    button = gr.Button(
        "Generate Cartoon Prompt",
        variant="primary"
    )

    output = gr.Textbox(
        label="Your Generated Prompt",
        lines=15
    )

    button.click(
        generate_prompt,
        inputs=[story, mood, duration, camera],
        outputs=output
    )

app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
