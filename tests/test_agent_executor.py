import asyncio

from src.agent.executor import AgentExecutor


def test_cancelled_execution_stores_terminal_result():
    asyncio.run(_run_cancelled_execution_case())


async def _run_cancelled_execution_case():
    executor = AgentExecutor()
    started = asyncio.Event()

    async def handler(agent_id, task):
        started.set()
        await asyncio.sleep(60)

    execute_task = asyncio.create_task(
        executor.execute("agent-1", {"id": "task-1"}, handler)
    )

    await started.wait()
    execution_id = next(iter(executor._active_tasks))

    assert executor.cancel(execution_id)

    returned_id = await execute_task
    result = executor.get_result(execution_id)

    assert returned_id == execution_id
    assert result["execution_id"] == execution_id
    assert result["agent_id"] == "agent-1"
    assert result["task_id"] == "task-1"
    assert result["status"] == "cancelled"
    assert result["error"] == "Execution cancelled"
    assert execution_id not in executor._active_tasks
