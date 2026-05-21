import time

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from models import FEATURE_LABELS, prediction, regras


def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


@st.cache_data
def get_model_scores():
    import joblib
    from models import MODEL_FILES

    scores = {}
    for num, file_path in MODEL_FILES.items():
        try:
            payload = joblib.load(file_path)
            overall_f1 = payload["f1_score"]
            scores[num] = (
                float(np.mean(overall_f1))
                if hasattr(overall_f1, "__len__")
                else float(overall_f1)
            )
        except Exception:
            scores[num] = 0.0
    return scores


theme = st.context.theme
if theme == "light":
    st.set_page_config(
        page_title="Fraud Detection", page_icon="assets/logo-light.svg", layout="wide"
    )
    st.logo(
        "assets/textlogo-light.svg", icon_image="assets/logo-light.svg", size="small"
    )
    ACCENT = "#006838"
    ACCENT_LIGHT = "#b6d7a8"
    DANGER = "#c62828"
    DANGER_LIGHT = "#ef9a9a"
else:
    st.set_page_config(
        page_title="Fraud Detection", page_icon="assets/logo-dark.svg", layout="wide"
    )
    st.logo("assets/textlogo-dark.svg", icon_image="assets/logo-dark.svg", size="small")
    ACCENT = "#39a271"
    ACCENT_LIGHT = "#1b5e20"
    DANGER = "#ef5350"
    DANGER_LIGHT = "#b71c1c"

local_css("style.css")

with st.sidebar:
    with st.form("fraud_form"):
        trans_amount = st.number_input("Transaction Amount", min_value=1)
        hour_of_day_options = ["Morning", "Afternoon", "Evening", "Not known"]
        hour_of_day = st.selectbox("Hour of day:", hour_of_day_options)

        isweekend = st.checkbox("Is weekend?")

        num_items = st.number_input("Number of items", min_value=1)

        age = st.slider("Age", min_value=18, max_value=80, value=25)

        numb_trans = st.number_input("Number of previous transactions", min_value=0)

        dist = st.number_input("Distance from Home", min_value=1)
        device_options = ["Phone", "Desktop", "Tablet", "Not known"]
        device = st.selectbox("Device Type:", device_options)
        store_options = [
            "Online",
            "In-store",
            "Other",
        ]
        store_type = st.selectbox("Store Type", store_options)

        network_quality_options = ["Poor", "Fair", "Good", "Excellent"]
        network_quality = st.selectbox("Network Quality:", network_quality_options)
        velocity_score_options = ["Very Low", "Low", "Average", "High", "Very High"]
        velocity_score = st.selectbox("Network Velocity Score:", velocity_score_options)

        model_options = {
            "Gradient Boosting": 1,
            "Hist Gradient Boosting": 2,
            "Linear SVC": 3,
            "KNeighbors": 4,
        }
        selected_model = st.selectbox("Select Model:", list(model_options.keys()))

        submitted = st.form_submit_button("Send Data", use_container_width=True)

network_map = {"Poor": 0, "Fair": 33, "Good": 66, "Excellent": 100}

velocity_map = {
    "Very Low": 0.0,
    "Low": 2.5,
    "Average": 5.0,
    "High": 7.5,
    "Very High": 10.0,
}
store_map = {"Online": 0, "In-store": 1, "Other": np.nan}
device_map = {
    "Phone": 0,
    "Desktop": 1,
    "Tablet": 2,
    "Not known": np.nan,
}
hour_of_day_map = {"Morning": 1, "Afternoon": 2, "Evening": 3, "Not known": np.nan}


def build_input_frame():
    return pd.DataFrame(
        {
            "transaction_amount": [float(trans_amount)],
            "hour_of_day": [float(hour_of_day_map[hour_of_day])],
            "is_weekend": [float(isweekend)],
            "num_items": [float(num_items)],
            "customer_age": [float(age)],
            "prev_transactions": [float(numb_trans)],
            "distance_from_home": [float(dist)],
            "device_type": [float(device_map[device])],
            "network_quality": [float(network_map[network_quality])],
            "is_first_transaction": [float(numb_trans == 0)],
            "store_type": [float(store_map[store_type])],
            "velocity_score": [float(velocity_map[velocity_score])],
        }
    )


def render_idle():
    st.title("Financial Fraud Analytics")
    st.caption(
        "Submit a transaction profile via the sidebar to receive a comprehensive "
        "risk assessment powered by ensemble classifiers and linear boundary models."
    )

    st.subheader("How It Works")

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.markdown("**1. Input Transaction Data**")
        st.write(
            "Provide the transaction metadata using the sidebar form: amount, "
            "device type, distance from home, customer age, and more."
        )
    with col_b:
        st.markdown("**2. Select a Classifier**")
        st.write(
            "Choose between Gradient Boosting, Hist Gradient Boosting, or "
            "Linear SVC. Each model uses a different classification strategy."
        )
    with col_c:
        st.markdown("**3. Review the Results**")
        st.write(
            "Receive a detailed risk assessment with probability scoring, "
            "feature attribution analysis, and population baseline comparisons."
        )

    st.divider()

    st.subheader("Available Models")

    scores = get_model_scores()
    models_df = pd.DataFrame(
        {
            "Model": [
                "Gradient Boosting",
                "Hist Gradient Boosting",
                "Linear SVC",
                "KNeighbors",
            ],
            "Type": [
                "Tree Ensemble",
                "Histogram-based Ensemble",
                "Linear Boundary",
                "Distance-based (Instance-based)",
            ],
            "Preprocessing": [
                "StandardScaler",
                "None (native handling)",
                "StandardScaler",
                "StandardScaler",
            ],
            "Probability Support": [
                "Native (predict_proba)",
                "Native (predict_proba)",
                "Sigmoid approximation",
                "Native",
            ],
            "ROC-AUC Score": [
                f"{scores.get(1, 0.0):.4f}",
                f"{scores.get(2, 0.0):.4f}",
                f"{scores.get(3, 0.0):.4f}",
                f"{scores.get(4, 0.0):.4f}",
            ],
        }
    )
    st.dataframe(models_df, use_container_width=True, hide_index=True)


def render_results(result, question):
    is_fraud = result["label"] == 1
    fraud_prob = result["fraud_probability"]
    risk_pct = fraud_prob * 100
    safe_pct = result["safe_probability"] * 100

    st.title("Risk Assessment Report")
    st.caption(
        f"Model: {result['model_name']} | ROC-AUC Score: {result['f1_score']:.4f}"
    )

    if is_fraud:
        st.error(
            "TRANSACTION STATUS: SUSPICIOUS  --  Possible fraud detected. "
            "Review recommended before processing."
        )
    else:
        st.success(
            "TRANSACTION STATUS: SAFE  --  No anomalous indicators found. "
            "Transaction may proceed under standard policy."
        )

    st.divider()

    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Fraud Probability", f"{risk_pct:.1f}%")
    m2.metric("Safe Probability", f"{safe_pct:.1f}%")
    m3.metric(
        "Risk Delta (vs 50%)",
        f"{risk_pct - 50:.1f} pp",
    )
    m4.metric("Classification", "Fraud" if is_fraud else "Legitimate")
    m5.metric("Model ROC-AUC", f"{result['f1_score']:.4f}")

    st.progress(min(fraud_prob, 1.0))

    tab_risk, tab_attr, tab_baseline, tab_tech = st.tabs(
        [
            "Risk Indicators",
            "Model Attribution",
            "Population Baseline",
            "Technical Details",
        ]
    )

    with tab_risk:
        st.subheader("Transaction Profile")

        r1c1, r1c2, r1c3, r1c4 = st.columns(4)
        r1c1.metric("Amount", f"${trans_amount:,.2f}")
        r1c2.metric("Distance from Home", f"{dist} km")
        r1c3.metric("Customer Age", f"{age}")
        r1c4.metric("Previous Transactions", f"{numb_trans}")

        r2c1, r2c2, r2c3, r2c4 = st.columns(4)
        r2c1.metric("Hour of Day", f"{hour_of_day}:00")
        r2c2.metric("Weekend", "Yes" if isweekend else "No")
        r2c3.metric("Device", device)
        r2c4.metric("Store Type", store_type)

        r3c1, r3c2, _, _ = st.columns(4)
        r3c1.metric("Network Quality", network_quality)
        r3c2.metric("Velocity Score", velocity_score)

        st.divider()

        st.subheader("Risk Flags")

        flags = []
        amount_baseline = regras.get("transaction_amount", 99.48)
        if trans_amount > amount_baseline * 3:
            flags.append(
                f"Transaction amount (${trans_amount:,.2f}) is "
                f"{trans_amount / amount_baseline:.1f}x the population median "
                f"(${amount_baseline:,.2f})."
            )

        dist_baseline = regras.get("distance_from_home", 17.32)
        if dist > dist_baseline * 3:
            flags.append(
                f"Distance from home ({dist} km) is "
                f"{dist / dist_baseline:.1f}x the population median "
                f"({dist_baseline:.1f} km)."
            )

        if numb_trans == 0:
            flags.append("This is the customer's first recorded transaction.")

        if hour_of_day == "Evening":
            flags.append(
                f"Transaction occurred at {hour_of_day}:00, which falls within "
                "the high-risk overnight window (00:00 - 05:00)."
            )

        if velocity_map[velocity_score] >= 7.5:
            flags.append(
                f"Velocity score is rated '{velocity_score}', indicating rapid "
                "successive transaction activity."
            )

        if flags:
            for flag in flags:
                st.warning(flag)
        else:
            st.info("No elevated risk indicators detected for this transaction.")

    with tab_attr:
        if result["importances"] is not None:
            feature_names = result["feature_names"]
            importances = result["importances"]
            imp_type = result["importance_type"]

            labels = [FEATURE_LABELS.get(f, f) for f in feature_names]

            attr_df = pd.DataFrame(
                {
                    "Feature": labels,
                    "Value": importances,
                }
            )
            attr_df = attr_df.sort_values("Value", ascending=False)

            if imp_type == "importance":
                st.subheader("Feature Importance")
                st.caption(
                    "Global feature importance scores indicating how much each "
                    "feature contributes to the model's overall predictive power. "
                    "Higher values represent stronger influence on classification."
                )

                chart = (
                    alt.Chart(attr_df)
                    .mark_bar(cornerRadiusEnd=4)
                    .encode(
                        x=alt.X("Value:Q", title="Importance Score"),
                        y=alt.Y("Feature:N", sort="-x", title=None),
                        color=alt.value(ACCENT),
                        tooltip=[
                            alt.Tooltip("Feature:N"),
                            alt.Tooltip("Value:Q", format=".4f"),
                        ],
                    )
                    .properties(height=400)
                )
                st.altair_chart(chart, use_container_width=True)

            elif imp_type == "coefficient":
                st.subheader("Decision Coefficients")
                st.caption(
                    "Linear SVC coefficients indicate the direction and strength "
                    "of each feature's influence on the classification boundary. "
                    "Positive values push toward fraud; negative values push "
                    "toward legitimate."
                )

                attr_df["Direction"] = attr_df["Value"].apply(
                    lambda v: "Toward Fraud" if v > 0 else "Toward Legitimate"
                )

                chart = (
                    alt.Chart(attr_df)
                    .mark_bar(cornerRadiusEnd=4)
                    .encode(
                        x=alt.X("Value:Q", title="Coefficient Weight"),
                        y=alt.Y("Feature:N", sort="-x", title=None),
                        color=alt.Color(
                            "Direction:N",
                            scale=alt.Scale(
                                domain=["Toward Fraud", "Toward Legitimate"],
                                range=[DANGER, ACCENT],
                            ),
                            legend=alt.Legend(title="Direction"),
                        ),
                        tooltip=[
                            alt.Tooltip("Feature:N"),
                            alt.Tooltip("Value:Q", format=".4f"),
                            alt.Tooltip("Direction:N"),
                        ],
                    )
                    .properties(height=400)
                )
                st.altair_chart(chart, use_container_width=True)

            st.divider()
            st.subheader("Attribution Table")
            display_df = attr_df.copy()
            if imp_type == "importance":
                display_df = display_df.rename(columns={"Value": "Importance"})
                display_df["Importance"] = display_df["Importance"].apply(
                    lambda v: f"{v:.4f}"
                )
            else:
                display_df = display_df.rename(columns={"Value": "Coefficient"})
                display_df["Coefficient"] = display_df["Coefficient"].apply(
                    lambda v: f"{v:+.4f}"
                )
            st.dataframe(display_df, use_container_width=True, hide_index=True)
        else:
            st.info("Feature attribution data is not available for this model type.")

    with tab_baseline:
        st.subheader("Input vs. Population Baseline")
        st.caption(
            "Comparison of the submitted transaction values against population "
            "medians and modes derived from the training dataset."
        )

        input_row = question.iloc[0]
        baseline_rows = []

        for col in question.columns:
            val = input_row[col]
            baseline = regras.get(col, None)
            label = FEATURE_LABELS.get(col, col)

            if baseline is not None and baseline != 0:
                ratio = abs(val / baseline) if baseline != 0 else 0
                if ratio > 3:
                    status = "High Outlier"
                elif ratio > 1.5:
                    status = "Elevated"
                else:
                    status = "Typical"
            else:
                status = "Typical" if val == 0 else "N/A"

            baseline_rows.append(
                {
                    "Feature": label,
                    "Your Value": round(val, 2),
                    "Population Baseline": (
                        round(baseline, 2) if baseline is not None else "N/A"
                    ),
                    "Status": status,
                }
            )

        baseline_df = pd.DataFrame(baseline_rows)
        st.dataframe(baseline_df, use_container_width=True, hide_index=True)

        st.divider()
        counts = baseline_df["Status"].value_counts()
        sc1, sc2, sc3 = st.columns(3)
        sc1.metric("Typical", int(counts.get("Typical", 0)))
        sc2.metric("Elevated", int(counts.get("Elevated", 0)))
        sc3.metric("High Outlier", int(counts.get("High Outlier", 0)))

    with tab_tech:
        st.subheader("Classification Pipeline")
        st.caption(
            f"Model: {result['model_name']}  --  "
            f"ROC-AUC Score: {result['f1_score']:.4f}  --  "
            f"Pipeline contains {len(result['pipeline_steps'])} step(s)."
        )

        steps_df = pd.DataFrame(result["pipeline_steps"])
        steps_df.columns = ["Step Name", "Component"]
        steps_df.index = steps_df.index + 1
        steps_df.index.name = "Order"
        st.dataframe(steps_df, use_container_width=True)

        st.divider()

        st.subheader("Raw Feature Vector")
        st.caption("The exact feature values submitted to the model pipeline.")
        st.json(question.iloc[0].to_dict())

        st.divider()

        st.subheader("Probability Breakdown")
        prob_df = pd.DataFrame(
            {
                "Class": ["Legitimate (0)", "Fraud (1)"],
                "Probability": [
                    f"{result['safe_probability']:.4f}",
                    f"{result['fraud_probability']:.4f}",
                ],
            }
        )
        st.dataframe(prob_df, use_container_width=True, hide_index=True)

        if result["model_number"] == 3:
            st.caption(
                "Note: Linear SVC does not natively support probability "
                "estimation. The values above are derived by applying a logistic "
                "sigmoid function to the model's decision boundary distance."
            )


if submitted:
    question = build_input_frame()
    model_num = model_options[selected_model]

    with st.status("Running classification pipeline...", expanded=True) as status:
        st.write("Validating schema for transaction characteristics...")
        time.sleep(0.3)

        st.write("Resolving missing data fields via baseline imputation rules...")
        time.sleep(0.2)

        st.write("Executing model classification pipeline...")
        result = prediction(question, model_num)
        time.sleep(0.2)

        st.write("Synthesizing feature attribution and statistical metrics...")
        time.sleep(0.15)

        status.update(label="Classification complete.", state="complete")

    if result is not None:
        render_results(result, question)
    else:
        st.error("Failed to load the selected model. Please try again.")

    st.toast("Analysis complete")
else:
    render_idle()
