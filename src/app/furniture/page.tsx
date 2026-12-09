
import { FurnitureList } from '@/components/furniture-list';

export default function FurniturePage() {
  return (
    <div className="container mx-auto max-w-7xl px-4 py-10 sm:py-12">
      <div className="text-center mb-12">
        <h1 className="text-balance text-4xl font-extrabold tracking-tight md:text-5xl">Furnish Your <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">New Home</span></h1>
        <p className="text-muted-foreground mt-4 max-w-2xl mx-auto">
          Discover stylish and affordable furniture to make your new space feel like home.
        </p>
      </div>
      <FurnitureList />
    </div>
  );
}
