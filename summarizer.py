import openai
from config import DEPLOYMENT_NAME
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
from schemas import SummaryResponse

def summarize(text: str) -> SummaryResponse:
    prompt = USER_PROMPT_TEMPLATE.format(content=text[:6000])

    response = openai.ChatCompletion.create(
        engine=DEPLOYMENT_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    raw_output = response["choices"][0]["message"]["content"]
    return SummaryResponse.parse_raw(raw_output)
