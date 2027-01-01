<script lang="ts">
	import { page } from '$app/state';
</script>

<section class="mx-auto max-w-xl px-4 py-20 text-center">
	<h1 class="text-4xl">Something went wrong</h1>
	<p class="mt-4 text-navy/70">{page.error?.message ?? 'Please try again.'}</p>
	<a href="/" class="mt-6 inline-block font-semibold text-blue">Back home</a>
</section>
