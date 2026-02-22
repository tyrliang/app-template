import "@testing-library/jest-dom"

// Mock localStorage for jsdom environment
const localStorageMock = {
  getItem: () => null,
  setItem: () => {},
  removeItem: () => {},
  clear: () => {},
}

Object.defineProperty(window, "localStorage", {
  value: localStorageMock,
})
