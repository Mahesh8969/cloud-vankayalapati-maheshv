let autocomplete;

function initAutocomplete() {
    console.log("Initializing Google Maps Autocomplete...");
    const locationInput = document.getElementById("location");

    // Initialize Autocomplete for the location input field
    autocomplete = new google.maps.places.Autocomplete(locationInput, {
        types: ["geocode"], // Restrict results to geographic locations
        componentRestrictions: { country: "us" }, // Optional: Restrict to a specific country
    });

    // Add a listener to handle place selection
    autocomplete.addListener("place_changed", () => {
        const place = autocomplete.getPlace();
        if (!place.geometry || !place.geometry.location) {
            console.error("No geometry available for selected place!");
            return;
        }
        console.log("Selected Place:", place.formatted_address);
    });
}

// Dynamically load the Google Maps API after the script is loaded
function loadGoogleMapsAPI() {
    const script = document.createElement("script");
    script.src = `https://maps.googleapis.com/maps/api/js?key=AIzaSyCRFrw6l2ocq9SFW00h01q6m6BVr_SPpjQ&libraries=places&callback=initAutocomplete`;
    script.async = true;
    script.defer = true;
    document.head.appendChild(script);
}

// Load the Google Maps API dynamically
loadGoogleMapsAPI();

document.getElementById("searchForm").onsubmit = async function (e) {
    e.preventDefault();

    const location = document.getElementById("location").value;
    const cuisine = document.getElementById("cuisine").value;
    const travel_mode = document.getElementById("travel_mode").value;
    const max_time = document.getElementById("max_time").value;

    try {
        const response = await fetch("/recommend", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ location, cuisine, travel_mode, max_time }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();

        const resultsTable = document.getElementById("results");
        resultsTable.innerHTML = ""; // Clear previous results

        if (data.recommendations.length === 0) {
            const row = resultsTable.insertRow();
            const cell = row.insertCell();
            cell.colSpan = 4;
            cell.textContent = "No restaurants found for the given criteria.";
            cell.style.textAlign = "center";
        } else {
            data.recommendations.forEach((restaurant) => {
                const row = resultsTable.insertRow();
                row.innerHTML = `
                    <td>${restaurant.name}</td>
                    <td>${restaurant.address}</td>
                    <td>${restaurant.rating}</td>
                    <td>${restaurant.travel_time} mins</td>
                `;
            });
        }

        const enhancedRecommendation = document.getElementById("enhancedRecommendation");
        enhancedRecommendation.innerHTML = `<h2>Enhanced Recommendation</h2><p>${data.enhanced_recommendation}</p>`;
    } catch (error) {
        console.error("Error fetching recommendations:", error);
        const resultsTable = document.getElementById("results");
        const row = resultsTable.insertRow();
        const cell = row.insertCell();
        cell.colSpan = 4;
        cell.textContent = "Error fetching recommendations. Please try again later.";
        cell.style.textAlign = "center";
    }
};
