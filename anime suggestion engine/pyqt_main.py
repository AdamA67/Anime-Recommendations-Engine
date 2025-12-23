import sys
import requests
import time
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea, QFrame
from PyQt6.QtGui  import QIcon, QPixmap, QMovie
from PyQt6.QtCore import Qt, QSize
from nlp import find_anime_index, get_similar_by_synopsis, tf_idf, extarct_synopsis, anime_list



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        synopses = extarct_synopsis()
        self.tfidf_matrix = tf_idf(synopses)
        self.setWindowTitle("Anime Reccomendation Engine")
        self.setGeometry(500,200,600,500)
        self.setWindowIcon(QIcon("image1.jfif"))
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1a1a2e;
            }
            QLineEdit {
                background-color: #16213e;
                color: white;
                border: 2px solid #7c3aed;
                border-radius: 10px;
                padding: 10px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #7c3aed;
                color: white;
                border: 2px solid #7c3aed;
                border-radius: 10px;
                padding: 10px 20px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #9333ea;
            }
            QScrollArea {
                background-color: #1a1a2e;
            }
            QWidget {
                background-color: #1a1a2e;
            }
        """)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        # Create the main vertical layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # Create horizontal layout for search row
        search_row = QHBoxLayout()

        # Create the search box
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Enter anime name...")
        self.search_box.returnPressed.connect(self.get_recommendations)

        # Create the button
        self.search_button = QPushButton("Get Recommendations")

        # Add search box and button to the horizontal layout
        search_row.addWidget(self.search_box)
        search_row.addWidget(self.search_button)
        self.search_button.clicked.connect(self.get_recommendations)

        # Add the search row to the main layout
        main_layout.addLayout(search_row)
        # Create scroll area for results
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("border: none;")

        # Container for results
        self.results_container = QWidget()
        self.results_layout = QVBoxLayout()
        self.results_container.setLayout(self.results_layout)

        scroll_area.setWidget(self.results_container)
        main_layout.addWidget(scroll_area)

        
    def get_recommendations(self):
        while self.results_layout.count():
            child = self.results_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        # Loading
        loading_label = QLabel("Loading recommendations...")
        loading_label.setStyleSheet("color: #7c3aed; font-size: 24px; font-weight: bold; padding: 20px;")
        self.results_layout.addWidget(loading_label)
        QApplication.processEvents()
        self.results_container.repaint()
        QApplication.processEvents()
        
        
        

        user_input = self.search_box.text()
        anime_index = find_anime_index(user_input)

        # Remove loading label
        while self.results_layout.count():
            child = self.results_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        if anime_index is not None:
            results = get_similar_by_synopsis(anime_index, self.tfidf_matrix)
            for score, index in results:
                anime = anime_list[index]
                
                # Create card
                card = QFrame()
                card.setStyleSheet("""
                    QFrame {
                        background-color: #16213e;
                        border-radius: 10px;
                        padding: 10px;
                        margin: 5px;
                    }
                """)
                card_layout = QHBoxLayout()
                card.setLayout(card_layout)
                
                # Image
                try:
                    image_data = requests.get(anime["image_url"]).content
                    pixmap = QPixmap()
                    pixmap.loadFromData(image_data)
                    pixmap = pixmap.scaled(80, 120, Qt.AspectRatioMode.KeepAspectRatio)
                    image_label = QLabel()
                    image_label.setPixmap(pixmap)
                    card_layout.addWidget(image_label)
                except:
                    pass
                
                # Text container
                text_layout = QVBoxLayout()
                
                # Title
                title = QLabel(anime["title"])
                title.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
                text_layout.addWidget(title)
                
                # Match percentage
                match_percent = int(score * 100)
                match_label = QLabel(f"{match_percent}% match")
                match_label.setStyleSheet("color: #10b981; font-size: 14px;")
                text_layout.addWidget(match_label)
                
                # Genres
                genres = ", ".join(anime["genres"])
                genre_label = QLabel(genres)
                genre_label.setStyleSheet("color: #888888; font-size: 12px;")
                text_layout.addWidget(genre_label)

                # Score
                score_value = anime["score"]
                score_label = QLabel(f"⭐ {score_value}/10")
                score_label.setStyleSheet("color: #fbbf24; font-size: 14px;")
                text_layout.addWidget(score_label)
                
                card_layout.addLayout(text_layout)
                self.results_layout.addWidget(card)
        else :
            no_results = QLabel("No results found. Try another anime name.")
            no_results.setStyleSheet("color: #ff6b6b; font-size: 16px; padding: 20px;")
            self.results_layout.addWidget(no_results)
        self.results_layout.addStretch()
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
