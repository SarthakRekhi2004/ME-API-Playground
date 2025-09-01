document.addEventListener("DOMContentLoaded", async function () {
  const experienceTimeline = document.getElementById("experience-timeline");

  experienceTimeline.innerHTML = '<div class="loading">Loading your experience...</div>';

  try {
    const response = await fetch("/api/experience");
    const experiences = await response.json();

    if (experiences.length === 0) {
      experienceTimeline.innerHTML = '<div class="no-data">No experience records found.</div>';
      return;
    }

    experienceTimeline.innerHTML = experiences
      .map((exp) => `
      <div class="experience-item">
        <div class="experience-date">${exp.duration}</div>
        <div class="experience-content">
          <h3 class="experience-title">${exp.title}</h3>
          <h4 class="experience-company">${exp.company}</h4>
          <div class="experience-description">${exp.description.replace(/\n/g, "<br>")}</div>
        </div>
      </div>
    `)
      .join("");
  } catch (error) {
    console.error("Error loading experience:", error);
    experienceTimeline.innerHTML =
      '<div class="error">Unable to load experience. Please check if the server is running.</div>';
  }
});
