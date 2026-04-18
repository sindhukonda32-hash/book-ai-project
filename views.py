from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer


# ✅ GET ALL BOOKS
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# ✅ ADD BOOK
@api_view(['POST'])
def add_book(request):
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Book added successfully"})
    return Response(serializer.errors)


# ✅ BOOK DETAIL
@api_view(['GET'])
def book_detail(request, pk):
    try:
        book = Book.objects.get(id=pk)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"})

    serializer = BookSerializer(book)
    return Response(serializer.data)


# ✅ RECOMMENDATION (simple logic)
@api_view(['GET'])
def recommend_books(request, pk):
    try:
        book = Book.objects.get(id=pk)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"})

    similar = Book.objects.filter(author=book.author).exclude(id=pk)

    return Response({
        "recommendations": [b.title for b in similar]
    })


# ✅ AI SUMMARY (simple — no API key needed)
@api_view(['POST'])
def summarize_book(request):
    text = request.data.get("description", "")

    if not text:
        return Response({"error": "No description provided"})

    return Response({
        "summary": f"This book is about: {text[:100]}..."
    })


# ✅ Q&A (Pseudo RAG)
@api_view(['POST'])
def ask_question(request):
    question = request.data.get("question", "")

    books = Book.objects.all()
    context = " ".join([b.description for b in books])

    return Response({
        "answer": f"Based on books: {context[:100]}... | Question: {question}"
    })


# ✅ GENRE CLASSIFICATION (rule-based)
@api_view(['POST'])
def predict_genre(request):
    text = request.data.get("description", "").lower()

    if "magic" in text or "wizard" in text:
        genre = "Fantasy"
    elif "love" in text or "romance" in text:
        genre = "Romance"
    elif "war" in text or "history" in text:
        genre = "History"
    elif "space" in text or "future" in text or "ai" in text:
        genre = "Sci-Fi"
    else:
        genre = "General"

    return Response({
        "genre": genre
    })