"""Use Azure Language to analyze a short, non-sensitive example."""

import argparse
import os
import sys

from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.exceptions import AzureError
from azure.identity import DefaultAzureCredential


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze the sentiment of a text.")
    parser.add_argument("text", help="Text to send to Azure; do not use sensitive data")
    args = parser.parse_args()

    endpoint = os.environ.get("AZURE_LANGUAGE_ENDPOINT")
    if not endpoint:
        print("Set AZURE_LANGUAGE_ENDPOINT to the lab resource endpoint.", file=sys.stderr)
        return 2

    try:
        with DefaultAzureCredential() as credential:
            client = TextAnalyticsClient(endpoint=endpoint, credential=credential)
            result = client.analyze_sentiment(documents=[args.text])[0]
            if result.is_error:
                print(f"Analysis failed: {result.error.code}: {result.error.message}", file=sys.stderr)
                return 1
            print(f"Sentiment: {result.sentiment}")
            print(
                f"Scores: positive={result.confidence_scores.positive:.3f}, "
                f"neutral={result.confidence_scores.neutral:.3f}, "
                f"negative={result.confidence_scores.negative:.3f}"
            )
    except AzureError as exc:
        print(f"Azure request failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
