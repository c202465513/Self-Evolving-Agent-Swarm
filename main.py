
import random
import json
from typing import List, Dict

class Memory:
    def __init__(self):
        self.history = []

    def add(self, record):
        self.history.append(record)

    def get_best_strategies(self):
        return sorted(self.history, key=lambda x: x["score"], reverse=True)[:3]


class Planner:
    def plan(self, task: str) -> List[str]:
        return [
            f"{task} - 数据分析",
            f"{task} - 内容生成",
            f"{task} - 发布策略"
        ]


class Worker:
    def __init__(self, name):
        self.name = name

    def execute(self, subtask: str, strategy: Dict):
        quality = random.uniform(0.5, 1.0)
        cost = random.uniform(0.1, 0.5)

        return {
            "worker": self.name,
            "task": subtask,
            "output": f"{self.name} 完成 {subtask}",
            "quality": quality,
            "cost": cost,
            "strategy": strategy
        }


class Critic:
    def evaluate(self, results: List[Dict]):
        for r in results:
            r["score"] = r["quality"] - r["cost"]
        return sorted(results, key=lambda x: x["score"], reverse=True)


class Strategist:
    def generate_strategy(self, memory: Memory):
        best = memory.get_best_strategies()
        if not best:
            return {"prompt_style": "default", "temperature": 0.7}

        base = best[0]["strategy"]
        return {
            "prompt_style": base["prompt_style"],
            "temperature": min(1.0, base["temperature"] + random.uniform(-0.1, 0.1))
        }


class MultiAgentSystem:
    def __init__(self):
        self.memory = Memory()
        self.planner = Planner()
        self.critic = Critic()
        self.strategist = Strategist()
        self.workers = [Worker(f"Worker-{i}") for i in range(3)]

    def run(self, task: str):
        print(f"\n🚀 开始任务: {task}")
        strategy = self.strategist.generate_strategy(self.memory)
        print(f"🧠 使用策略: {strategy}")

        subtasks = self.planner.plan(task)
        results = []

        for sub in subtasks:
            for w in self.workers:
                results.append(w.execute(sub, strategy))

        ranked = self.critic.evaluate(results)
        best = ranked[0]

        print(f"🏆 最优结果: {best['output']} (score={best['score']:.3f})")
        self.memory.add(best)
        return best


if __name__ == "__main__":
    system = MultiAgentSystem()
    tasks = ["小红书运营增长", "短视频涨粉", "电商转化提升"]

    for t in tasks:
        system.run(t)

    print("\n📚 历史记录:")
    print(json.dumps(system.memory.history, indent=2, ensure_ascii=False))
