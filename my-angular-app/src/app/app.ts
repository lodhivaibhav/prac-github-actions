import { Component, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

interface Todo {
  id: number;
  text: string;
  done: boolean;
}

@Component({
  imports: [FormsModule],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly isLoggedIn = signal(false);
  protected username = '';
  protected password = '';
  protected readonly loginError = signal('');

  protected newTodo = '';
  protected readonly todos = signal<Todo[]>([]);
  private nextId = 1;

  protected login(): void {
    if (this.username.trim() === 'admin' && this.password === 'admin') {
      this.isLoggedIn.set(true);
      this.loginError.set('');
      this.username = '';
      this.password = '';
    } else {
      this.loginError.set('Invalid credentials. Use admin / admin.');
    }
  }

  protected logout(): void {
    this.isLoggedIn.set(false);
  }

  protected addTodo(): void {
    const text = this.newTodo.trim();
    if (!text) return;
    this.todos.update((list) => [...list, { id: this.nextId++, text, done: false }]);
    this.newTodo = '';
  }

  protected toggleTodo(id: number): void {
    this.todos.update((list) =>
      list.map((todo) => (todo.id === id ? { ...todo, done: !todo.done } : todo)),
    );
  }

  protected deleteTodo(id: number): void {
    this.todos.update((list) => list.filter((todo) => todo.id !== id));
  }
}
