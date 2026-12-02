
import streamlit as st
import requests


# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔍",
    layout="wide"
)


API_URL = "http://127.0.0.1:8000/research"


# App title
st.title("🔍 AI Research Assistant")
st.write("An Agentic AI system that autonomously researches your goals.")


# Research input
st.subheader("Enter Your Research Goal")

goal = st.text_area(
    "What do you want to research?",
    placeholder="Example: Research the latest developments in Generative AI",
    height=120
)


# Research button
if st.button("Start Research", type="primary"):

    if not goal.strip():
        st.warning("Please enter a research goal.")

    else:
        try:
            with st.spinner("AI Agent is researching. Please wait..."):

                response = requests.post(
                    API_URL,
                    json={"goal": goal},
                    timeout=300
                )

                response.raise_for_status()
                result = response.json()

            st.success("Research completed successfully!")

            # Research Plan
            st.header("📋 Research Plan")

            st.json(result["plan"])

            # Task Results
            st.header("⚙️ Task Execution Results")

            for task in result["task_results"]:

                with st.expander(
                    f"Task {task.get('task_id')} - "
                    f"{task.get('tool', 'Unknown Tool')}"
                ):
                    st.write("Status:", task.get("status"))

                    if "output" in task:
                        st.write("Output:")
                        st.json(task["output"])

                    if "error" in task:
                        st.error(task["error"])

            # Errors
            st.header("⚠️ Execution Errors")

            if result["errors"]:
                for error in result["errors"]:
                    st.error(error)
            else:
                st.success("No execution errors.")

            # Final Report
            st.header("📄 Final Research Report")

            st.markdown(result["final_report"])

            # Download Report
            st.download_button(
                label="Download Research Report",
                data=result["final_report"],
                file_name="research_report.md",
                mime="text/markdown"
            )

        except requests.exceptions.Timeout:
            st.error("Research request timed out. Please try again.")

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI backend. "
                "Please start the backend server."
            )

        except requests.exceptions.HTTPError as error:
            st.error(f"API Error: {error}")

        except Exception as error:
            st.error(f"Something went wrong: {error}")


# Footer
st.divider()

st.caption("Powered by Groq, LangGraph, Tavily, FastAPI and Streamlit")
