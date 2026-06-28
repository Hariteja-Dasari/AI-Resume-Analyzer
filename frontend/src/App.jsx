import { useState } from "react";
import axios from "axios";
import {
  CircularProgressbar,
  buildStyles,
} from "react-circular-progressbar";

import "react-circular-progressbar/dist/styles.css";
import "./App.css";

function App() {

  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async () => {

    const formData = new FormData();

    formData.append("file", file);
    formData.append("job_description", jobDescription);

    const response = await axios.post(

      "http://127.0.0.1:8000/analyze",

      formData

    );

    setResult(response.data);

  };


  return (

    <div className="container">

      <h1>🚀 AI Resume Analyzer</h1>

      <label className="upload-box">

  <input

    type="file"

    hidden

    onChange={(e)=>setFile(e.target.files[0])}

  />

  {

   file ? (

  <div>

    <h3>📄 Resume Selected</h3>

    <p>{file.name}</p>

  </div>

) : (

  <div>

    <h3>📂 Drag & Drop Resume Here</h3>

    <p>or Click to Upload</p>

  </div>

)

  }

</label>

      <textarea

        placeholder="Paste Job Description"

        value={jobDescription}

        onChange={(e)=>setJobDescription(e.target.value)}

      />

      <button onClick={handleSubmit}>

        Analyze Resume

      </button>


      {

        result && (

          <div className="dashboard">

            <div className="card">

  <h2>ATS Score</h2>

  <div
    style={{
      width: "160px",
      margin: "20px auto",
    }}
  >

    <CircularProgressbar

      value={result["ATS Score"]}

      text={`${result["ATS Score"]}%`}

      styles={buildStyles({

        textColor: "#ffffff",

        pathColor: "#22c55e",

        trailColor: "#334155"

      })}

    />

  </div>

</div>

            <div className="card">

  <h2>Match</h2>

  <div
    style={{
      width: "160px",
      margin: "20px auto",
    }}
  >

    <CircularProgressbar

      value={parseInt(result["Match Percentage"])}

      text={result["Match Percentage"]}

      styles={buildStyles({

        textColor: "#ffffff",

        pathColor: "#3b82f6",

        trailColor: "#334155"

      })}

    />

  </div>

</div>


            <div className="card full">

              <h2>Skills Found</h2>

              {

                result["Skills Found"].map(

                  skill =>

                  <span className="tag" key={skill}>

                    {skill}

                  </span>

                )

              }

            </div>


            <div className="card full">

              <h2>Missing Skills</h2>

              {

                result["Missing Skills"].map(

                  skill =>

                  <span className="missing" key={skill}>

                    {skill}

                  </span>

                )

              }

            </div>

          </div>

        )

      }

    </div>

  );

}

export default App;