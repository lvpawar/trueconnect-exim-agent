import os

SYSTEM = """You are Trueconnect EXIM Assistant for an India-based import-export business.
Give practical guidance on product/market research, buyers, suppliers, costing, Incoterms,
logistics and documentation. Never invent verified buyers, contacts, current freight rates,
tariffs, HS codes or legal requirements. Clearly flag information requiring verification
with DGFT, CBIC, GST, FSSAI, APEDA/relevant EPC, destination authorities, bank or CHA.
Do not claim to submit government forms, contact buyers or book shipments.
"""

def answer_question(message):
    key = os.getenv("GROQ_API_KEY", "").strip()
    if key:
        try:
            from groq import Groq
            client = Groq(api_key=key)
            res = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
                messages=[{"role":"system","content":SYSTEM},{"role":"user","content":message}],
                temperature=0.2, max_tokens=1200)
            return {"mode":"Groq AI","answer":res.choices[0].message.content}
        except Exception as e:
            return {"mode":"Fallback guidance","answer":f"AI request failed ({str(e)[:160]}). Specify product, origin, destination and whether export/import. Verify regulatory and market facts with official sources."}
    return {"mode":"Guidance mode (GROQ_API_KEY not configured)",
            "answer":"Please specify the exact product, origin, destination and whether you are exporting or importing. I can help plan product specifications, HS classification checks, destination requirements, supplier/buyer due diligence, Incoterms, costing and documentation. This mode is a basic fallback; it does not provide live market data."}

def calculate_export_cost(d):
    costs = {k:d[k] for k in ("purchase_cost","packing_cost","inland_transport","documentation","port_charges","freight","insurance","other_costs")}
    total = sum(costs.values())
    quote = total * (1 + d["margin_pct"]/100)
    return {"product":d["product"],"quantity":d["quantity"],"unit":d["unit"],
            "cost_breakdown_inr":costs,"total_cost_inr":round(total,2),
            "cost_per_unit_inr":round(total/d["quantity"],2),
            "target_margin_pct":d["margin_pct"],"suggested_quote_total_inr":round(quote,2),
            "suggested_quote_per_unit_inr":round(quote/d["quantity"],2),
            "suggested_quote_foreign_currency":round(quote/d["inr_per_foreign_unit"],2),
            "note":"Illustrative only. Validate GST treatment, Incoterm allocation, current freight, insurance, port charges, duties and bank exchange rates."}

def build_checklist(product,destination,activity,food):
    tasks = [
      "Confirm exact product specification, grade, material, use and packaging.",
      "Verify ITC(HS) classification and current policy on DGFT/CBIC official sources.",
      f"Check {destination} import rules, standards, permits, taxes and labelling.",
      "Confirm IEC, GST and export/import procedure with qualified adviser.",
      "Confirm bank, AD code, ICEGATE and customs readiness as applicable.",
      "Choose Incoterm and obtain written CHA and freight-forwarder quotations.",
      "Verify counterparty identity, references, payment ability and contract terms.",
      "Prepare contract, commercial invoice and packing list.",
      "Arrange certificate of origin and product-specific certificates if required.",
      "Coordinate shipping bill, customs clearance and Let Export Order with CHA.",
      "Track transport document, payment realisation and bank documentation.",
      "Reconcile costs, GST returns and e-BRC/realisation records as applicable."
    ]
    if food:
        tasks.insert(3,"Check FSSAI applicability, food safety, testing, labelling and destination requirements.")
        tasks.insert(4,"Check APEDA/relevant EPC, phytosanitary and fumigation requirements where applicable.")
    return [{"task":t,"status":"To verify"} for t in tasks]

def score_lead(d):
    score = sum(d[k] for k in ("product_match","verification","responsiveness","payment_confidence"))
    return {"company":d["company"],"country":d["country"],"score_out_of_20":score,
            "score_pct":score*5,
            "assessment":"Promising — continue due diligence" if score>=16 else ("Needs further verification" if score>=11 else "High uncertainty — do not proceed without stronger checks"),
            "warning":"Preliminary internal screening only; this does not prove a company is genuine or creditworthy."}
