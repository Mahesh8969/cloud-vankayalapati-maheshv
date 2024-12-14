/** Global variable for Google Autocomplete */
let autocomplete;

/** Variable to store the API key dynamically fetched from the backend */
let googleApiKey;

/**
 * Fetches Google API key dynamically from the backend
 * @returns {Promise<string>} The Google Maps script URL containing the API key
 * @throws {Error} If the API key fetch fails
 */
async function fetchGoogleApiKey() {
    try {
        const response = await fetch("/api/maps-script");
        if (!response.ok) {
            throw new Error("Failed to fetch Google Maps API script URL");
        }

        const data = await response.json();
        if (data.script_url) {
            // Extract the API key from the script URL
            const urlParams = new URLSearchParams(new URL(data.script_url).search);
            googleApiKey = urlParams.get("key"); // Store the API key in the variable
            console.log("Fetched Google API Key:", googleApiKey);
            return data.script_url; // Return the full script URL
        } else {
            throw new Error("Script URL not found in response");
        }
    } catch (error) {
        console.error("Error fetching Google API Key:", error);
        alert("Failed to fetch Google Maps API. Please try again later.");
        throw error; // Rethrow the error to handle it properly
    }
}

//require('dotenv').config();

// const google_api_key = process.env.GOOGLE_API_KEY;

/**
 * Initializes Google Maps Autocomplete functionality
 * Sets up autocomplete for location input with US-only restriction
 */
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
            alert("Invalid place selected. Please try again.");
            return;
        }
        console.log("Selected Place:", place.formatted_address); // Log the selected address
    });
}

/**
 * Dynamically loads the Google Maps API using the backend-generated script URL
 * Creates and appends script tag with API URL to document head
 */
async function loadGoogleMapsAPI() {
    try {
        // Fetch the script URL from the backend
        const response = await fetch("/api/maps-script");
        if (!response.ok) {
            throw new Error("Failed to fetch Google Maps API script URL");
        }

        const data = await response.json();
        console.log(data.script_url)
        if (data.script_url) {
            // Create a script element to load the API dynamically
            const script = document.createElement("script");
            script.src = data.script_url;
            script.async = true;
            script.defer = true;

            script.onerror = () => {
                alert("Failed to load Google Maps API.");
            };

            document.head.appendChild(script); // Append the script to the document
        } else {
            throw new Error("Script URL not found in response");
        }
    } catch (error) {
        console.error("Error loading Google Maps API:", error);
        alert("Failed to load Google Maps API. Please try again later.");
    }
}

/**
 * Fetches address from latitude and longitude using Google Geocoding API
 * @param {number} lat - Latitude coordinate
 * @param {number} lon - Longitude coordinate
 * @returns {Promise<string|null>} Formatted address or null if fetch fails
 */
async function getAddressFromCoordinates(lat, lon) {
    const url = `https://maps.googleapis.com/maps/api/geocode/json?latlng=${lat},${lon}&key=${googleApiKey}`; // Call the backend API
    try {
        const response = await fetch(url); // Fetch geocoding data from backend
        if (!response.ok) throw new Error("Failed to fetch address");
        const data = await response.json();
        // Return the first formatted address, or "Address not found" if no results
        return data.results[0]?.formatted_address || "Address not found";
    } catch (error) {
        console.error("Geocoding API Error:", error);
        return null;
    }
}

/**
 * Event listener for "Use Current Location" button
 * Uses browser's geolocation API to get current coordinates
 * Converts coordinates to address using Google Geocoding
 */
document.getElementById("currentLocationBtn").addEventListener("click", () => {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            async (position) => {
                const { latitude, longitude } = position.coords; // Get latitude and longitude
                console.log("Current Location:", latitude, longitude); // Log the coordinates
                const address = await getAddressFromCoordinates(latitude, longitude); // Get address from coordinates
                if (address) {
                    document.getElementById("location").value = address; // Set address in the input field
                } else {
                    alert("Unable to fetch address. Please try again.");
                }
            },
            () => alert("Failed to get your location. Enable location services.") // Error handling for geolocation
        );
    } else {
        alert("Geolocation is not supported in your browser."); // If geolocation is not available
    }
});

/**
 * Handles form submission for restaurant recommendations
 * Sends form data to backend and updates UI with results
 * @param {Event} e - Form submission event
 */
document.getElementById("searchForm").onsubmit = async function (e) {
    e.preventDefault(); // Prevent default form submission

    // Get values from the form
    const location = document.getElementById("location").value;
    const cuisine = document.getElementById("cuisine").value;
    const travel_mode = document.getElementById("travel_mode").value;
    const max_time = document.getElementById("max_time").value;

    try {
        // Send POST request to the backend with form data
        const response = await fetch("/recommend", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ location, cuisine, travel_mode, max_time }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json(); // Parse response JSON

        // Update the results table
        const resultsTable = document.getElementById("results");
        resultsTable.innerHTML = ""; // Clear previous results

        if (data.recommendations.length === 0) {
            // If no recommendations are found
            const row = resultsTable.insertRow();
            const cell = row.insertCell();
            cell.colSpan = 4;
            cell.textContent = "No restaurants found for the given criteria.";
            cell.style.textAlign = "center";
        } else {
            // Populate table with recommendations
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

        // Display enhanced recommendations
        const enhancedRecommendation = document.getElementById("enhancedRecommendation");
        enhancedRecommendation.innerHTML = `<h2>Enhanced Recommendation</h2><p>${data.enhanced_recommendation}</p>`;
    } catch (error) {
        console.error("Error fetching recommendations:", error); // Log error
        const resultsTable = document.getElementById("results");
        const row = resultsTable.insertRow();
        const cell = row.insertCell();
        cell.colSpan = 4;
        cell.textContent = "Error fetching recommendations. Please try again later.";
        cell.style.textAlign = "center";
    }
};

// Initialize Google Maps functionality
loadGoogleMapsAPI();
fetchGoogleApiKey();