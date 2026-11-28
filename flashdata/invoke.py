import json

from flashdata.client import FlashDataClient, normalize_response_format
from flashdata.parameters import build_payload


def invoke(tool, source, parameters):
    client = FlashDataClient(tool.runtime.credentials.get("api_key"))
    if source == "get_job":
        result = client.get_job(parameters.get("job_id"))
        yield tool.create_text_message(json.dumps(result, ensure_ascii=False))
        yield tool.create_json_message(result)
        return
    if source == "get_job_results":
        response_format = normalize_response_format(parameters.get("response_format"))
        result = client.get_job_results(parameters.get("job_id"), response_format=response_format)
        output = result.get("output")
        if response_format == "markdown" and isinstance(output, dict) and isinstance(output.get("content"), str):
            yield tool.create_text_message(output["content"])
        else:
            yield tool.create_text_message(json.dumps(result, ensure_ascii=False))
        yield tool.create_json_message(result)
        return
    if source == "youtube_download":
        payload = build_payload(source, parameters, tool.runtime.credentials.get("download_storage"))
        result = client.submit_download(payload)
        yield tool.create_text_message(json.dumps(result, ensure_ascii=False))
        yield tool.create_json_message(result)
        return
    response_format = normalize_response_format(parameters.get("response_format"))
    payload = build_payload(source, parameters, tool.runtime.credentials.get("download_storage"))
    result = client.query(payload, response_format=response_format)
    # In markdown mode, emit LLM-ready Markdown directly in text while keeping metadata in json.
    if response_format == "markdown":
        yield tool.create_text_message(result["content"])
    else:
        yield tool.create_text_message(json.dumps(result, ensure_ascii=False))
    yield tool.create_json_message(result)
