package main

// The import statements import the necessary packages for the application
import (
	"bytes"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"github.com/go-chi/chi/v5"
)

// The Ticket struct defines the structure of a ticket
type Ticket struct {
	Type        string `json:"type"`
	Name        string `json:"name"`
	Subject     string `json:"subject"`
	Email       string `json:"email"`
	Description string `json:"description"`
}

// The createTicket function handles the creation of a new ticket
func createTicket(w http.ResponseWriter, r *http.Request) {
	var ticket Ticket

	// These if statements check if the request is valid
	if err := json.NewDecoder(r.Body).Decode(&ticket); err != nil {
		http.Error(w, "Invalid request", http.StatusBadRequest)
		return
	}

	// These if statements check if the required fields are present
	if ticket.Subject == "" || ticket.Description == "" {
		http.Error(w, "Missing required fields", http.StatusBadRequest)
		return
	}

	// This goroutine sends a notification to Slack
	go notifySlack(ticket)

	// This sets the response headers and status code
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(http.StatusCreated)

	// This sends the response
	json.NewEncoder(w).Encode(map[string]string{
		"message": "Ticket received successfully",
	})
}

// The notifySlack function sends a notification to Slack
func notifySlack(ticket Ticket) {
	token := os.Getenv("SLACK_BOT_TOKEN")
	channel := os.Getenv("SLACK_CHANNEL_ID")

	if token == "" || channel == "" {
		return
	}

	// This formats the sender's name for the Slack message
	from := ticket.Name
	if ticket.Email != "" {
		from = fmt.Sprintf("%s (%s)", ticket.Name, ticket.Email)
	}
	if from == "" || from == " ()" {
		from = "Anonymous"
	}

	// This formats the message to be sent to Slack
	text := fmt.Sprintf(
		"*New %s ticket*\n*From:* %s\n*Subject:* %s\n\n%s",
		ticket.Type, from, ticket.Subject, ticket.Description,
	)

	// This creates the payload for the Slack API
	payload, err := json.Marshal(map[string]string{
		"channel": channel,
		"text":    text,
	})
	if err != nil {
		log.Printf("slack notify: marshal error: %v", err)
		return
	}

	// This creates the request to the Slack API
	req, err := http.NewRequest(http.MethodPost, "https://slack.com/api/chat.postMessage", bytes.NewReader(payload))
	if err != nil {
		log.Printf("slack notify: request error: %v", err)
		return
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Authorization", "Bearer "+token)

	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		log.Printf("slack notify: request failed: %v", err)
		return
	}
	defer resp.Body.Close()

	// This decodes the response from the Slack API
	var result struct {
		OK    bool   `json:"ok"`
		Error string `json:"error"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&result); err != nil {
		log.Printf("slack notify: decode error: %v", err)
		return
	}
	if !result.OK {
		log.Printf("slack notify: API error: %s", result.Error)
	}
}

// The main function sets up the router and starts the server
func main() {
	router := chi.NewRouter()

	router.Post("/api/tickets", createTicket)

	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}

	log.Printf("Ticket API running on :%s", port)
	log.Fatal(http.ListenAndServe(":"+port, router))
}
