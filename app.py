from flask import Flask, render_template, request, jsonify
from uuid import uuid4

app = Flask("EventEaseCalendar")

# In-memory list to store events
events = []


# Route for the main calendar page
@app.route("/")
def home():
    return render_template("cal.html", events=events)


# Route to add or update an event
@app.route("/add-event", methods=["POST"])
def add_event():
    data = request.json
    event_date = data.get("date")
    event_title = data.get("title")
    event_description = data.get("description")
    todo_list = data.get("todoList", [])
    event_id = data.get("id")  # Get the ID from the request to find specific event

    # Check if updating an existing event by ID
    existing_event = next((event for event in events if event["id"] == event_id), None)

    if existing_event:
        # Update the existing event's title, description, and todo list
        existing_event["title"] = event_title
        existing_event["description"] = event_description
        existing_event["todoList"] = todo_list
        message = f"Event '{event_title}' updated for {event_date}"
    else:
        # Create a new event if none exists with the provided ID
        new_event = {
            "id": event_id or str(uuid4()),  # Ensure new events have unique IDs
            "title": event_title,
            "start": event_date,
            "description": event_description,
            "todoList": todo_list,
        }
        events.append(new_event)
        message = f"Event '{event_title}' added for {event_date}"

    return jsonify(
        {
            "message": message,
            "event": new_event if not existing_event else existing_event,
        }
    )


@app.route("/delete-event", methods=["POST"])
def delete_event():
    data = request.json
    event_id = data.get("id")
    global events
    events = [
        event for event in events if event["id"] != event_id
    ]  # Filter by unique ID
    return jsonify({"message": "Event deleted successfully"})


# Route for the essay generator page
@app.route("/essay")
def essay():
    return render_template("essay.html")


# Route to generate an essay
@app.route("/generate-essay", methods=["POST"])
def generate_essay():
    data = request.json
    topic = data.get("topic", "")
    word_count = int(data.get("wordCount", 800))
    essay_type = data.get("essayType", "expository")
    
    if not topic:
        return jsonify({"error": "Topic is required"}), 400
    
    # Generate essay based on parameters
    essay_content = create_essay(topic, word_count, essay_type)
    
    return jsonify({
        "essay": essay_content,
        "topic": topic,
        "wordCount": word_count,
        "essayType": essay_type
    })


def create_essay(topic, word_count, essay_type):
    """Generate an essay based on the given parameters"""
    
    # Calculate approximate paragraph count (assuming ~150 words per paragraph)
    num_paragraphs = max(3, word_count // 150)
    
    # Essay structure templates
    if essay_type == "argumentative":
        essay = generate_argumentative_essay(topic, num_paragraphs)
    elif essay_type == "descriptive":
        essay = generate_descriptive_essay(topic, num_paragraphs)
    elif essay_type == "narrative":
        essay = generate_narrative_essay(topic, num_paragraphs)
    else:  # expository
        essay = generate_expository_essay(topic, num_paragraphs)
    
    return essay


def generate_argumentative_essay(topic, num_paragraphs):
    """Generate an argumentative essay"""
    essay = f"<h2>{topic}</h2>\n\n"
    
    essay += f"<p>The debate surrounding {topic.lower()} has become increasingly significant in contemporary discourse. This essay will examine the various perspectives on this issue, presenting compelling arguments that demonstrate the complexity and importance of {topic.lower()}. Through careful analysis of evidence and logical reasoning, we will explore why this topic demands our attention and consideration.</p>\n\n"
    
    essay += f"<p>First and foremost, it is essential to understand the fundamental arguments in favor of {topic.lower()}. Proponents argue that this position is supported by substantial evidence and logical reasoning. The benefits are multifaceted, ranging from practical advantages to broader societal implications. Research has consistently shown that when we consider {topic.lower()} from this perspective, we can identify numerous positive outcomes that extend beyond immediate concerns.</p>\n\n"
    
    for i in range(num_paragraphs - 4):
        if i % 2 == 0:
            essay += f"<p>Furthermore, examining {topic.lower()} from an alternative viewpoint reveals additional layers of complexity. Critics of the mainstream position raise valid concerns that merit serious consideration. These counterarguments highlight potential drawbacks, unintended consequences, and ethical considerations that cannot be dismissed lightly. A thorough analysis requires us to engage with these opposing views honestly and thoughtfully.</p>\n\n"
        else:
            essay += f"<p>However, when we weigh the evidence objectively, the arguments supporting {topic.lower()} prove more compelling. The empirical data, combined with theoretical frameworks and real-world applications, demonstrates the validity of this position. While acknowledging the concerns raised by critics, we must recognize that the benefits substantially outweigh the potential drawbacks, particularly when appropriate safeguards and considerations are implemented.</p>\n\n"
    
    essay += f"<p>Moreover, the implications of {topic.lower()} extend far beyond the immediate context. This issue intersects with broader questions about society, ethics, and human progress. By addressing {topic.lower()} thoughtfully and comprehensively, we position ourselves to make informed decisions that will impact future generations. The responsibility to engage with this topic seriously cannot be overstated.</p>\n\n"
    
    essay += f"<p>In conclusion, the examination of {topic.lower()} reveals a complex landscape of arguments, evidence, and implications. While reasonable people may disagree on specific aspects, the weight of evidence supports a nuanced understanding that acknowledges both the benefits and challenges. Moving forward, it is crucial that we continue to engage with this topic critically and constructively, remaining open to new evidence while maintaining rigorous standards of reasoning and analysis.</p>"
    
    return essay


def generate_descriptive_essay(topic, num_paragraphs):
    """Generate a descriptive essay"""
    essay = f"<h2>{topic}</h2>\n\n"
    
    essay += f"<p>Imagine standing before {topic.lower()}, taking in every detail with heightened awareness. The experience engages all the senses, creating a vivid tapestry of impressions that linger in memory long after the moment has passed. This essay will paint a comprehensive picture of {topic.lower()}, exploring its characteristics, qualities, and the profound impact it has on those who encounter it.</p>\n\n"
    
    essay += f"<p>The visual aspects of {topic.lower()} immediately capture attention. The interplay of colors, shapes, and textures creates a striking composition that draws the eye and holds it captive. Light and shadow dance across surfaces, revealing subtle details that might otherwise go unnoticed. Every angle offers a new perspective, each view contributing to a deeper understanding of the whole.</p>\n\n"
    
    for i in range(num_paragraphs - 4):
        if i % 3 == 0:
            essay += f"<p>Beyond the visual, {topic.lower()} engages other senses in equally compelling ways. The sounds associated with it create an auditory landscape that complements and enhances the overall experience. Whether subtle or pronounced, these acoustic elements add depth and dimension, transforming observation into immersion. The rhythm and cadence of these sounds become part of the essential character of {topic.lower()}.</p>\n\n"
        elif i % 3 == 1:
            essay += f"<p>The tactile qualities of {topic.lower()} invite interaction and exploration. Textures range from smooth to rough, from soft to firm, each surface telling its own story. Temperature variations add another layer of sensory information, while the physical presence creates a tangible connection between observer and observed. These physical characteristics contribute significantly to the overall impression and understanding.</p>\n\n"
        else:
            essay += f"<p>The atmosphere surrounding {topic.lower()} possesses its own distinctive quality. There is an intangible essence that permeates the space, affecting mood and perception in subtle but meaningful ways. This ambiance results from the combination of all sensory elements working in harmony, creating an experience that transcends the sum of its individual components.</p>\n\n"
    
    essay += f"<p>The emotional resonance of {topic.lower()} cannot be overlooked. It evokes responses that range from quiet contemplation to powerful emotion, touching something deep within the human experience. These feelings arise naturally from the encounter, shaped by personal history, cultural context, and individual sensitivity. The emotional dimension adds profound meaning to the purely sensory experience.</p>\n\n"
    
    essay += f"<p>In reflecting upon {topic.lower()}, we recognize that description alone cannot fully capture its essence. Yet through careful attention to detail and thoughtful observation, we can convey something of its nature and significance. The richness of the experience, the depth of impression, and the lasting impact all testify to the remarkable qualities that make {topic.lower()} worthy of such detailed consideration and appreciation.</p>"
    
    return essay


def generate_narrative_essay(topic, num_paragraphs):
    """Generate a narrative essay"""
    essay = f"<h2>{topic}</h2>\n\n"
    
    essay += f"<p>The story of {topic.lower()} begins in a moment that seemed ordinary at the time, yet would prove to be the catalyst for extraordinary events. Like many significant experiences, it started quietly, without fanfare or warning. Looking back now, the signs were there, subtle hints of what was to come, but in the moment, there was only the present, unfolding one second at a time.</p>\n\n"
    
    essay += f"<p>As events began to unfold, the true nature of {topic.lower()} started to reveal itself. What had seemed simple grew complex, layers of meaning and significance emerging with each passing moment. The initial impressions gave way to deeper understanding, though that understanding came gradually, earned through experience rather than granted all at once. Each step forward brought new revelations and new questions.</p>\n\n"
    
    for i in range(num_paragraphs - 4):
        if i % 3 == 0:
            essay += f"<p>The journey through {topic.lower()} was not without its challenges. Obstacles appeared, some anticipated, others completely unexpected. There were moments of doubt, times when the path forward seemed unclear or the goal unreachable. Yet these difficulties, frustrating as they were in the moment, proved essential to the overall experience. They tested resolve, built character, and ultimately made the eventual outcome more meaningful.</p>\n\n"
        elif i % 3 == 1:
            essay += f"<p>Along the way, there were also moments of unexpected beauty and grace. Small victories punctuated the larger narrative, providing encouragement and motivation to continue. Connections were made, insights gained, and perspectives shifted in ways that would have seemed impossible at the outset. These positive experiences balanced the challenges, creating a richer, more nuanced story.</p>\n\n"
        else:
            essay += f"<p>The people encountered during this journey added their own dimensions to the story of {topic.lower()}. Each individual brought unique perspectives, experiences, and wisdom. Some offered support and encouragement, others provided necessary challenges or alternative viewpoints. These interactions shaped the narrative in profound ways, demonstrating that no significant experience occurs in isolation.</p>\n\n"
    
    essay += f"<p>As the experience progressed, patterns began to emerge. What had seemed random or chaotic revealed underlying structure and meaning. The narrative arc of {topic.lower()} became clearer, showing how each element connected to the others, how early events set the stage for later developments. This growing awareness transformed participation into understanding, action into wisdom.</p>\n\n"
    
    essay += f"<p>Looking back on the complete story of {topic.lower()}, the transformation is evident. What began as one thing evolved into something quite different, richer and more complex than could have been imagined at the start. The journey changed not just the external circumstances but also the internal landscape, leaving lasting impressions and valuable lessons. This narrative, with all its twists and turns, its challenges and triumphs, stands as a testament to the power of experience and the importance of remaining open to wherever the story may lead.</p>"
    
    return essay


def generate_expository_essay(topic, num_paragraphs):
    """Generate an expository essay"""
    essay = f"<h2>{topic}</h2>\n\n"
    
    essay += f"<p>Understanding {topic.lower()} requires a comprehensive examination of its various aspects, components, and implications. This essay will provide a thorough exploration of this subject, breaking down complex concepts into clear, accessible explanations. By examining {topic.lower()} systematically, we can develop a well-rounded understanding that encompasses both fundamental principles and nuanced details.</p>\n\n"
    
    essay += f"<p>To begin, it is essential to establish a clear definition and context for {topic.lower()}. At its core, this concept encompasses several key elements that work together to form a coherent whole. The historical development of {topic.lower()} provides valuable insight into its current form and function. Over time, understanding has evolved, shaped by new discoveries, changing perspectives, and accumulated experience.</p>\n\n"
    
    for i in range(num_paragraphs - 4):
        if i % 3 == 0:
            essay += f"<p>One of the primary aspects of {topic.lower()} involves its fundamental mechanisms and processes. These underlying systems operate according to specific principles that can be identified and explained. By understanding how these mechanisms function, we gain insight into why {topic.lower()} behaves as it does and what factors influence its operation. This knowledge forms the foundation for more advanced understanding.</p>\n\n"
        elif i % 3 == 1:
            essay += f"<p>The practical applications of {topic.lower()} extend across multiple domains and contexts. In real-world situations, these principles manifest in various ways, each adapted to specific circumstances and requirements. Examining concrete examples helps illustrate abstract concepts, making them more tangible and relatable. These applications demonstrate the relevance and utility of understanding {topic.lower()} thoroughly.</p>\n\n"
        else:
            essay += f"<p>Several factors influence how {topic.lower()} operates and develops. These variables interact in complex ways, creating outcomes that depend on specific combinations of conditions. Some factors exert direct influence, while others work more subtly, shaping results through indirect pathways. Recognizing these influences and their interactions is crucial for comprehensive understanding.</p>\n\n"
    
    essay += f"<p>The broader implications of {topic.lower()} merit careful consideration. Beyond immediate applications and direct effects, this subject connects to larger questions and wider contexts. These connections reveal how {topic.lower()} fits into bigger pictures, relating to other concepts and contributing to broader understanding. Recognizing these relationships enriches our comprehension and reveals new avenues for exploration.</p>\n\n"
    
    essay += f"<p>In summary, {topic.lower()} represents a multifaceted subject that rewards careful study and thoughtful analysis. Through systematic examination of its components, mechanisms, applications, and implications, we develop a robust understanding that serves as a foundation for further learning and practical application. This knowledge, built on clear explanations and logical organization, enables us to engage with {topic.lower()} confidently and effectively.</p>"
    
    return essay


if __name__ == "__main__":
    app.run(debug=True)
