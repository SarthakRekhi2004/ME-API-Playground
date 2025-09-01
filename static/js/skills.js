document.addEventListener("DOMContentLoaded", async function () {
  const skillsGrid = document.getElementById("skills-grid");

  try {
    const response = await fetch("/api/skills");
    const skills = await response.json();

    if (skills.length === 0) {
      skillsGrid.innerHTML = '<div class="loading">No skills found.</div>';
      return;
    }

    skillsGrid.innerHTML = skills
      .map(
        (skill) => `
      <div class="skill-card">
        <div class="skill-header">
          <span class="skill-name">${skill.name}</span>
          <span class="skill-level-number">${skill.level}/5</span>
        </div>
        <div class="skill-progress">
          <div class="skill-progress-fill" style="width: ${(skill.level / 5) * 100}%"></div>
        </div>
      </div>
    `
      )
      .join("");
  } catch (error) {
    console.error("Error loading skills:", error);
    skillsGrid.innerHTML = '<div class="loading">Error loading skills.</div>';
  }
});
