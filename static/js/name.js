document.addEventListener("DOMContentLoaded", async function () {
  // Set default values immediately
  document.getElementById("profile-name").textContent = "Sarthak Rekhi";
  document.getElementById("profile-email").textContent = "sarthakrekhi@hotmail.com";
  document.getElementById("profile-summary").textContent =
    "Results-driven Python Developer skilled in backend development, database optimization, and web application design. Adept at automating workflows, building scalable systems, and delivering intuitive interfaces using Python, Flask, MySQL, and front-end technologies. Currently pursuing B.Tech in Information Technology at Manipal University Jaipur with CGPA: 8.24.";

  // Handle profile image elements
  const profileImage = document.getElementById("profile-image");
  const avatarFallback = document.getElementById("avatar-fallback");

  // Set default profile image
  if (profileImage) {
    profileImage.style.display = "block";
    if (avatarFallback) avatarFallback.style.display = "none";

    // Handle image load error
    profileImage.addEventListener("error", function () {
      profileImage.style.display = "none";
      if (avatarFallback) avatarFallback.style.display = "flex";
    });
  }

  // Try to fetch updated data from API
  try {
    const response = await fetch("/profile");
    const profile = await response.json();

    if (profile.name) {
      document.getElementById("profile-name").textContent = profile.name;
      document.getElementById("profile-email").textContent = profile.email;
      document.getElementById("profile-summary").textContent = profile.summary;

      // Update profile image if available from database
      if (profile.profile_image && profileImage) {
        profileImage.src = `/static/${profile.profile_image}`;
      }
    }
  } catch (error) {
    console.error("Error loading profile from API:", error);
  }
});
