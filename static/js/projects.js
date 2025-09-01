document.addEventListener('DOMContentLoaded', async function() {
    const projectsGrid = document.getElementById('projects-grid');
    
    try {
        const response = await fetch('/api/projects');
        const projects = await response.json();
        
        if (projects.length === 0) {
            projectsGrid.innerHTML = '<div class="loading">No projects found.</div>';
            return;
        }
        
        projectsGrid.innerHTML = projects.map(project => `
            <div class="project-card">
                <h3 class="project-title">${project.title}</h3>
                <p class="project-description">${project.description}</p>
                ${project.skill ? `<span class="project-skill">${project.skill}</span>` : ''}
            </div>
        `).join('');
        
    } catch (error) {
        console.error('Error loading projects:', error);
        projectsGrid.innerHTML = '<div class="loading">Error loading projects.</div>';
    }
});
