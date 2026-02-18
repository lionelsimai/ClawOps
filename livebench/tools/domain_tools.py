"""
ClawOps Tools
"""
import json, random, uuid

TOOLS = [
    json.loads('{"type":"function","function":{"name":"decide_activity","description":"Choose next activity.","parameters":{"type":"object","properties":{"activity":{"type":"string"},"reasoning":{"type":"string"}},"required":["activity","reasoning"]}}}'),
    json.loads('{"type":"function","function":{"name":"place_order","description":"Place Order tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"check_inventory","description":"Check Inventory tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"negotiate_vendor","description":"Negotiate Vendor tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"plan_logistics","description":"Plan Logistics tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"analyze_demand","description":"Analyze Demand tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"optimize_process","description":"Optimize Process tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"review_financials","description":"Review Financials tool.","parameters":{"type":"object","properties":{"task_id":{"type":"string"},"content":{"type":"string"}}}}}'),
    json.loads('{"type":"function","function":{"name":"learn","description":"Save insight to knowledge base.","parameters":{"type":"object","properties":{"topic":{"type":"string"},"knowledge":{"type":"string"}},"required":["topic","knowledge"]}}}'),
    json.loads('{"type":"function","function":{"name":"get_status","description":"Check balance and metrics.","parameters":{"type":"object","properties":{}}}}'),
]

def execute_tool(tool_name, args, tracker, work_mgr, kb, day):
    if tool_name == "decide_activity":
        return f"Activity: {args.get('activity')} — {args.get('reasoning','')}"
    elif tool_name == "learn":
        kb.append(dict(topic=args.get("topic",""), knowledge=args.get("knowledge",""), day=day))
        return f"Learned: {args.get('topic')}. {len(kb)} entries."
    elif tool_name == "get_status":
        s = tracker.get_state()
        return f"Balance: ${s[\'balance\']:.4f} | Tier: {s[\'tier\']} | Day: {s[\'day\']}/{s[\'total_days\']} | Revenue: ${s[\'total_revenue\']:.4f} | Tasks: {s[\'total_tasks\']}"
    else:
        result = work_mgr.process_task(tool_name, args, day)
        if result.get("earned", 0) > 0: tracker.record_task(result["id"], tool_name, result["quality"], result["earned"])
        if result.get("penalty", 0) > 0: tracker.record_penalty(result["penalty"])
        return result.get("message", f"{tool_name} done")
