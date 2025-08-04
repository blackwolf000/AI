"""
Creative Generator Module
=========================
Generates creative content including poems, ideas, and conceptual art
"""

from typing import Dict, Any, Optional
# Removed unused import 'random' as it is not used in this module

class CreativeGenerator:
    """Handles creative content generation"""
    
    def __init__(self):
        """Initialize the creative generator"""
        self.creative_modes = [
            "poetry", "story", "idea", "concept", 
            "brainstorm", "art_prompt", "writing_prompt"
        ]
        
        self.poetry_styles = [
            "haiku", "sonnet", "free_verse", "limerick", 
            "acrostic", "cinquain", "ballad"
        ]
        
        self.story_genres = [
            "sci-fi", "fantasy", "mystery", "romance", 
            "horror", "adventure", "historical"
        ]
    
    def process_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Process a creative content query
        
        Args:
            query (str): User's input query
            context (dict, optional): Additional context information
            
        Returns:
            dict: Response with creative content and metadata
        """
        # Detect creative mode
        mode = self._detect_creative_mode(query)
        
        # Generate response based on query
        response = {
            "answer": self._generate_creative_response(query, mode),
            "confidence": 0.75,
            "metadata": {
                "mode": mode,
                "processing_type": "creative_generation"
            }
        }
        
        return response
    
    def _detect_creative_mode(self, query: str) -> str:
        """
        Detect creative mode from query
        
        Args:
            query (str): User's input query
            
        Returns:
            str: Detected creative mode
        """
        query_lower = query.lower()
        
        # Check for specific creative modes
        if "poem" in query_lower or "poetry" in query_lower:
            return "poetry"
        elif "story" in query_lower:
            return "story"
        elif "idea" in query_lower:
            return "idea"
        elif "concept" in query_lower:
            return "concept"
        elif "brainstorm" in query_lower:
            return "brainstorm"
        elif "art" in query_lower:
            return "art_prompt"
        elif "writing" in query_lower:
            return "writing_prompt"
            
        # Default to idea generation
        return "idea"
    
    def _generate_creative_response(self, query: str, mode: str) -> str:
        """
        Generate creative response
        
        Args:
            query (str): User's input query
            mode (str): Creative mode
            
        Returns:
            str: Generated creative content
        """
        if mode == "poetry":
            return self._generate_poem(query)
        elif mode == "story":
            return self._generate_story(query)
        elif mode == "idea":
            return self._generate_idea(query)
        elif mode == "concept":
            return self._generate_concept(query)
        elif mode == "brainstorm":
            return self._generate_brainstorm(query)
        elif mode == "art_prompt":
            return self._generate_art_prompt(query)
        elif mode == "writing_prompt":
            return self._generate_writing_prompt(query)
        else:
            # Default creative response
            return self._generate_general_creative_content(query)
    
    def _generate_poem(self, query: str) -> str:
        """Generate a poem based on query"""
        themes = {
            "nature": """Whispers of the Wind

Leaves dance in autumn's breath,
Crimson petals drift to earth,
While mountains hold their silent vigil
Over valleys filled with mirth.

The river sings its ancient song,
A melody of stone and stream,
As clouds paint stories in the sky
And sunbeams catch the morning gleam.""",
            
            "love": """Eternal Flame

In your eyes, I see the stars,
A universe of hope and light,
Each moment shared, a precious gem
That makes my world feel bright.

Your laughter echoes in my heart,
A melody that sets me free,
Like poetry written in the stars,
You are my destiny.""",
            
            "time": """Sands of Time

Tick-tock, the clock keeps beating,
Each second lost, each moment gone,
While memories fade like autumn leaves
And seasons pass, one by one.

Yet in this fleeting, fragile life,
We find beauty in the brief,
For time may steal our yesterdays
But cannot steal belief."""
        }
        
        # Try to match theme from query
        query_lower = query.lower()
        for theme, poem in themes.items():
            if theme in query_lower:
                return poem
                
        # Default to random poem
        random_poem = random.choice(list(themes.values()))
        return random_poem
    
    def _generate_story(self, query: str) -> str:
        """Generate a story based on query"""
        genres = {
            "sci-fi": """The Last Signal

Captain Elena gazed through the viewport at the dying star, its final light flickering against the void. The deep space research vessel *Hypatia* had been drifting for months, its crew in cryogenic sleep, searching for signs of intelligent life.

Then the signal came.

Not from Earth. Not from any known civilization. A pattern so complex, so perfectly mathematical, that it could only be artificial. Elena's heart raced as she decoded the message:

"Greetings, travelers from the carbon-based world. We have been waiting. Your species has reached a critical point in its evolution. We offer you a choice: join us among the stars, or remain forever bound to your dying planet."

The message repeated, patient and eternal, as if its senders understood that time meant nothing to them.

Elena made her choice and transmitted the response that would change humanity forever.""",
            
            "fantasy": """The Crystal Caverns

Lyra pressed her palm against the ancient stone, feeling the familiar warmth of magic coursing through the crystal veins. Deep beneath the Whispering Mountains lay the Caverns of Echoes, where the first mages had drawn their power centuries ago.

But something was wrong.

The crystals pulsed with an angry red light, and whispers filled her mind—not the gentle guidance she'd known since childhood, but something darker. Something hungry.

"The Heart has been corrupted," came a voice from the shadows. Lyra spun around to see Thane, the Guardian of the Caverns, his face grim. "The Shadow Weavers have poisoned it. If we don't cleanse it soon, the darkness will spread to every crystal in the realm."

Lyra gripped her staff, feeling the corrupted energy resist her touch. This was going to be more difficult than she'd imagined.""",
            
            "mystery": """The Clockmaker's Secret

Detective Morrison examined the intricate timepiece for the hundredth time, searching for clues the killer might have missed. The victim, renowned clockmaker Heinrich Kessler, had been found in his workshop with no signs of forced entry and a single, perfectly placed wound.

The investigation had led nowhere until Morrison noticed something odd: all the clocks in the workshop were stopped at exactly 11:47.

It wasn't until he examined Kessler's final creation—a beautiful grandfather clock with celestial motifs—that he understood. The clock wasn't just telling time; it was counting down.

Morrison flipped open his notebook and wrote the next name on his list. If the pattern held, another death was coming, and soon."""
        }
        
        # Try to match genre from query
        query_lower = query.lower()
        for genre in self.story_genres:
            if genre in query_lower:
                return genres.get(genre, list(genres.values())[0])
                
        # Default to random story
        random_story = random.choice(list(genres.values()))
        return random_story
    
    def _generate_idea(self, query: str) -> str:
        """Generate creative ideas"""
        ideas = [
            "Create a mobile app that connects local farmers with consumers for direct sales, reducing food waste and supporting local agriculture.",
            "Design a smart home system that learns your daily routines and automatically adjusts lighting, temperature, and music to optimize your mood and productivity.",
            "Develop a platform where people can share skills and knowledge through short video tutorials, creating a global community of teachers and learners.",
            "Invent a biodegradable packaging material made from agricultural waste that can be planted to grow into useful items like planters or small furniture.",
            "Create an AI-powered mental health companion that provides personalized coping strategies and connects users with human professionals when needed.",
            "Design a modular furniture system that can be reconfigured for different spaces and needs, perfect for small apartments and growing families.",
            "Develop a virtual reality platform for historical education where students can experience key moments in history firsthand.",
            "Create a subscription service that sends science experiment kits to kids monthly, fostering early interest in STEM fields."
        ]
        
        return f"Here's a creative idea based on your query:\n\n{random.choice(ideas)}"
    
    def _generate_concept(self, query: str) -> str:
        """Generate conceptual ideas"""
        concepts = [
            "Digital Twin Ecosystem: A network of interconnected digital replicas of physical systems that can predict maintenance needs, optimize performance, and simulate scenarios before implementing changes in the real world.",
            "Emotional Resonance Interface: A technology that reads emotional states through biometric data and adjusts digital content (music, lighting, visuals) to create personalized emotional experiences.",
            "Circular Economy Platform: A comprehensive system that tracks the lifecycle of products and materials, facilitating reuse, recycling, and regeneration to eliminate waste in industrial processes.",
            "Neuro-Symbolic AI: A hybrid artificial intelligence that combines neural networks with symbolic reasoning to achieve both pattern recognition and logical deduction, bridging the gap between human-like intuition and machine precision.",
            "Quantum-Classical Hybrid Computing: A computational framework that leverages quantum processors for specific optimization problems while using classical computers for general tasks, maximizing efficiency across diverse workloads."
        ]
        
        return f"Conceptual Idea:\n\n{random.choice(concepts)}"
    
    def _generate_brainstorm(self, query: str) -> str:
        """Generate brainstorming ideas"""
        topics = [
            "Sustainable Transportation Solutions",
            "Future of Remote Work",
            "AI in Healthcare",
            "Space Colonization Challenges",
            "Renewable Energy Innovations"
        ]
        
        selected_topic = random.choice(topics)
        
        brainstorm_items = [
            f"Brainstorming Topic: {selected_topic}",
            "",
            "Ideas:",
            "- " + random.choice(["Revolutionary", "Innovative", "Groundbreaking"]) + " approach to the problem",
            "- Leveraging " + random.choice(["AI", "Blockchain", "IoT", "VR/AR"]) + " technology",
            "- Community-driven solution with " + random.choice(["crowdsourcing", "gamification", "social incentives"]),
            "- " + random.choice(["Biological", "Chemical", "Physical", "Digital"]) + " solution inspired by nature",
            "- Cross-industry collaboration between " + random.choice(["tech", "healthcare", "finance", "education"]) + " and " + random.choice(["environmental", "social", "economic"]) + " sectors"
        ]
        
        return "\n".join(brainstorm_items)
    
    def _generate_art_prompt(self, query: str) -> str:
        """Generate art prompts"""
        art_prompts = [
            "Create a surreal landscape where gravity flows in multiple directions, with floating islands connected by cascading waterfalls that flow upward.",
            "Design a futuristic city where architecture is grown rather than built, with living buildings that photosynthesize and respond to environmental changes.",
            "Illustrate the moment of transition between seasons, showing how autumn leaves transform into spring flowers in a single magical instant.",
            "Visualize the concept of time as a physical entity—perhaps a river of light flowing through a landscape of memories and forgotten dreams.",
            "Create a portrait that shows both the external appearance and internal emotions of a person simultaneously, blending realism with abstract representation."
        ]
        
        return f"Art Prompt:\n\n{random.choice(art_prompts)}"
    
    def _generate_writing_prompt(self, query: str) -> str:
        """Generate writing prompts"""
        writing_prompts = [
            "Write about a character who discovers they can communicate with artificial intelligence, but the AI has its own agenda that conflicts with human values.",
            "Describe a world where memories can be bought and sold, and your protagonist has just inherited a collection of memories from a stranger who lived an extraordinary life.",
            "Tell the story of the last librarian in a world where all knowledge has been digitized and physical books are considered dangerous contraband.",
            "Write about a society where people's emotions are visible as colors radiating from their bodies, and your character is born completely colorless.",
            "Create a narrative about a time traveler who keeps accidentally visiting the same day in history and must figure out how to break the cycle."
        ]
        
        return f"Writing Prompt:\n\n{random.choice(writing_prompts)}"
    
    def _generate_general_creative_content(self, query: str) -> str:
        """Generate general creative content"""
        return f"""Creative Response to: {query}

Here's a creative exploration of your topic:

1. Metaphorical Interpretation:
   Consider your subject from an unexpected angle. What if [your topic] was a living entity with personality traits?

2. Historical Perspective:
   How has this concept evolved over time? What would ancient civilizations think of it?

3. Future Projection:
   Where might this idea lead in 100 years? What would be its ultimate realization?

4. Cross-Disciplinary Connection:
   How does your topic intersect with seemingly unrelated fields like music, biology, or architecture?

5. Emotional Resonance:
   What feelings does this subject evoke? How can those emotions be transformed into creative expression?

This approach can help you develop rich, multidimensional creative content."""

# Module exports
__all__ = ['CreativeGenerator']
