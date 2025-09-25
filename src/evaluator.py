import json
import pandas as pd
from constants import ROOT_DIR
from model import execute_sql_query, translate_to_sql


def sql_compare(db_name, answer_sql, pred_sql):
    try:
        answer_result = execute_sql_query(db_name, answer_sql)
        pred_result = execute_sql_query(db_name, pred_sql)
    except Exception as e:
        print(f"Error executing SQL: {e}")
        return False

    pred_result.columns = answer_result.columns

    return answer_result.equals( pred_result)
 
def evaluate(db_name):
    with open(ROOT_DIR / f"data/{db_name}/pairs.json", "r") as f:
        pairs = json.load(f)
    results = []
    for example in pairs:
        q = example["question"]
        sql = example["SQL"]

        pred_sql = translate_to_sql(db_name, q)

        sql_score = sql_compare(db_name, sql, pred_sql)

        results.append({
            "question": q,
            "sql": sql,
            "pred_sql": pred_sql,
            "sql_score": sql_score
        })
    with open(ROOT_DIR / f"evaluation_results/{db_name}/results.json", "w") as f:
        json.dump(results, f, indent=4)


if __name__ == "__main__":
    evaluate("titanic")
