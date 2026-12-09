
import { CateringList } from '@/components/catering-list';

export default function CateringPage() {
  return (
    <div className="container mx-auto max-w-7xl px-4 py-10 sm:py-12">
      <div className="text-center mb-12">
        <h1 className="text-balance text-4xl font-extrabold tracking-tight md:text-5xl">Find the <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">Perfect Caterer</span></h1>
        <p className="text-muted-foreground mt-4 max-w-2xl mx-auto">
          From traditional feasts to modern cuisine, discover the best catering services for your next event.
        </p>
      </div>
      <CateringList />
    </div>
  );
}
